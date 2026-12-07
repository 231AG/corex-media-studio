"""Render the original Corex hardcover illustrations in Blender 4.3.

blender -b -t 2 -P build.py -- upright stack registers
Set COREX_BOOK_PREVIEW=1 for a smaller review render. Set COREX_BOOK_SOURCE=1
to save compressed editable Blender projects without rendering. Each item's active
collection retains its own editable boards, pages, print, icon and ribbon.
"""
from pathlib import Path
import math
import os
import sys
import bpy
from mathutils import Vector

OUT = Path(__file__).resolve().parent
ROOT = next(p for p in OUT.parents if (p / 'brand/fonts').exists())
NAMES = ['Fees', 'Attendance', 'Grades']
EXAMPLES = [('Fee item', 'Tuition'), ('Roll call', 'Present'), ('Subject', 'English')]
PI = math.pi
sRGB = lambda u: u / 12.92 if u <= .04045 else ((u + .055) / 1.055) ** 2.4


def color(hexcode):
    return [sRGB(int(hexcode[i:i+2], 16) / 255) for i in range(0, 6, 2)] + [1]


def material(name, shade, rough=.55, metal=0, textured=False):
    m = bpy.data.materials.new(name)
    m.diffuse_color = color(shade)
    m.use_nodes = True
    nodes = m.node_tree.nodes
    links = m.node_tree.links
    bs = nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value = color(shade)
    bs.inputs['Roughness'].default_value = rough
    bs.inputs['Metallic'].default_value = metal
    if textured:
        tc = nodes.new('ShaderNodeTexCoord')
        thread = nodes.new('ShaderNodeTexNoise')
        thread.inputs['Scale'].default_value = 310
        thread.inputs['Detail'].default_value = 2
        links.new(tc.outputs['Object'],thread.inputs['Vector'])
        bump = nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value = .19
        bump.inputs['Distance'].default_value = .0018
        links.new(thread.outputs['Fac'],bump.inputs['Height'])
        links.new(bump.outputs['Normal'],bs.inputs['Normal'])
        ramp = nodes.new('ShaderNodeValToRGB')
        base = color(shade)
        ramp.color_ramp.elements[0].color=[v*.79 for v in base[:3]]+[1]
        ramp.color_ramp.elements[1].color=[min(v*1.11+.005,1) for v in base[:3]]+[1]
        links.new(thread.outputs['Fac'], ramp.inputs['Fac'])
        links.new(ramp.outputs['Color'],bs.inputs['Base Color'])
    return m


def link(obj):
    part.objects.link(obj)
    return obj


def cube(name, at, size, mat, bevel=.008):
    x,y,z=[v/2 for v in size]
    verts=[(a*x,b*y,c*z) for a,b,c in [
        (-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),
        (-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]]
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    mesh.materials.append(mat)
    ob=link(bpy.data.objects.new(name,mesh))
    ob.location=at; ob.parent=book
    if bevel:
        mod=ob.modifiers.new('Rounded binding','BEVEL')
        mod.width=bevel; mod.segments=4
        mod.harden_normals=True
        ob.modifiers.new('Weighted surface normals','WEIGHTED_NORMAL')
    return ob


def line(name, xyz, mat, width=.003, closed=False):
    curve=bpy.data.curves.new(name,'CURVE')
    curve.dimensions='3D'; curve.bevel_depth=width; curve.bevel_resolution=2
    curve.use_fill_caps=True
    spline=curve.splines.new('POLY')
    spline.points.add(len(xyz)-1)
    for pt,coord in zip(spline.points,xyz): pt.co=(*coord,1)
    spline.use_cyclic_u=closed
    curve.materials.append(mat)
    obj=link(bpy.data.objects.new(name,curve));obj.parent=book
    return obj


def ink(name,word,x,y,z,size,mat,weight='regular',align='CENTER'):
    # Mesh texturing keeps Inter's variable-font contours exact, including small counters.
    from PIL import Image, ImageDraw, ImageFont
    import tempfile
    pixels=256
    fontpath=str(ROOT/'brand/fonts/Inter[opsz,wght].ttf')
    font=ImageFont.truetype(fontpath,pixels)
    try: font.set_variation_by_axes([22, 620 if 'category' in name or 'title' in name else 530])
    except (OSError,IndexError): pass
    box=font.getbbox(word)
    pad=8
    w,h=box[2]-box[0]+2*pad,box[3]-box[1]+2*pad
    layer=Image.new('RGBA',(w,h),(255,255,255,0))
    ImageDraw.Draw(layer).text((pad-box[0],pad-box[1]),word,font=font,fill='white')
    # A fixed high-DPI alpha stencil is reusable in other rendering tools.
    with tempfile.NamedTemporaryFile(suffix='.png') as tmp:
        layer.save(tmp.name)
        image=bpy.data.images.load(tmp.name)
        image.name='Inter print · '+word
        image.pack()
    material=mat.copy();material.name='Letterpress · '+word
    nodes=material.node_tree.nodes
    tex=nodes.new('ShaderNodeTexImage');tex.image=image
    material.node_tree.links.new(tex.outputs['Alpha'],nodes.get('Principled BSDF').inputs['Alpha'])
    wid,hei=w/pixels*size*.85,h/pixels*size*.85
    x0=x if align=='LEFT' else x-wid/2
    z0=z-hei/2
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata([(x0,y,z0),(x0+wid,y,z0),(x0+wid,y,z0+hei),(x0,y,z0+hei)],[],[(0,1,2,3)])
    uv=mesh.uv_layers.new()
    for loop,coord in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]):loop.uv=coord
    mesh.materials.append(material)
    o=link(bpy.data.objects.new(name,mesh));o.parent=book
    return o


def icon(idx, cx, cy, cz, size, mat):
    def path(pts,closed=False):
        line(NAMES[idx]+' stamp',[(cx+x*size,cy,cz+z*size) for x,z in pts],mat,.032*size,closed)
    def oval(rx,rz,zc):
        return [(rx*math.cos(t*2*PI/52),zc+rz*math.sin(t*2*PI/52)) for t in range(52)]
    if idx==0:
        path(oval(.44,.17,.26),True)
        for z in [.17,-.02,-.21]:
            path([(-.44,z+.09)]+[(-.44*math.cos(t*PI/32),z-.16*math.sin(t*PI/32)) for t in range(33)]+[(.44,z+.09)])
        path([(-.44,.27),(-.44,-.21)]);path([(.44,.27),(.44,-.21)])
    elif idx==1:
        path([(-.39,-.37),(.39,-.37),(.39,.28),(-.39,.28)],True)
        path([(-.39,.08),(.39,.08)])
        for x in [-.23,.23]:path([(x,.18),(x,.41)])
        for x in [-.21,0,.21]:
            for z in [-.05,-.21]: path([(x-.035,z),(x+.035,z)])
    else:
        path(oval(.34,.34,.08),True)
        path([(0,.29),(.052,.16),(.19,.15),(.085,.056),(.12,-.077),(0,.006),(-.12,-.077),(-.085,.056),(-.19,.15),(-.052,.16)],True)
        path([(-.20,-.19),(-.28,-.48),(-.12,-.40),(-.006,-.49),(.06,-.24)])
        path([(.12,-.24),(.23,-.46),(.32,-.38)])


def set_book(i,at,angles):
    global book,part
    part=bpy.data.collections.new(NAMES[i]+' · assembled layers')
    bpy.context.scene.collection.children.link(part)
    book=link(bpy.data.objects.new(NAMES[i],None))
    book.location=at
    book.rotation_euler=[math.radians(a) for a in angles]


def upright(i):
    w=[1.15,1.18,1.12][i]; h=[2.08,1.98,1.87][i]; d=.315
    set_book(i,[(-1.15,.12,0),(0,-.07,0),(1.19,-.17,0)][i],(0,0,[-8,-5,-4][i]))
    m=cloth[i]; pen=pens[i]
    cube('Bound leaves',(0,0,h/2),(w-.075,d-.049,h-.065),paper,.011)
    for k in range(1,28):
        yy=-d/2+.024+k*(d-.048)/29
        line('Leaf edges',[(w/2-.036,yy,.049),(w/2-.036,yy,h-.045),(-w/2+.061,yy,h-.032)],leaf,.00085)
    for side in (-1,1):
        cube('Cloth-covered board',(0,side*(d/2-.009),h/2),(w,.027,h),m,.012)
    cube('Rounded cloth spine',(-w/2+.038,0,h/2),(.102,d+.015,h+.006),m,.034)
    fy=-d/2-.006
    line('Pressed hinge',[(-w/2+.095,fy,.035),(-w/2+.095,fy,h-.033)],seams[i],.0042)
    for zz in [.064,.085,h-.077]:
        line('Foil rule',[(-w/2+.102,fy,zz),(w/2-.034,fy,zz)],foils[i],.0028)
    icon(i,.044,fy-.002,h*.64,.352,foils[i])
    ink('Embossed cover title',NAMES[i],.047,fy-.003,h*.465,[.235,.161,.227][i],pen)
    # A short marker peeks out between grade-book leaves.
    if i==2: cube('Cloth index tab',(w/2-.012,-.029,h*.74),(.060,.020,.16),orange,.007)


def stack(i):
    widths=[3.03,3.14,3.20]; w=widths[i]; d=1.53; h=[.48,.48,.51][i]
    set_book(i,[(-.08,.04,.99),(0,-.035,.51),(.035,0,0)][i],(0,0,[-2.0,1.4,-1.5][i]))
    m=cloth[i];pen=pens[i]
    cube('Bound textblock',(.004,.025,h/2),(w-.088,d-.09,h-.108),paper,.021)
    for j in range(2,25):
        z=.045+j*(h-.102)/26
        line('Fore-edge paper grain',[(w/2-.036,-d/2+.065,z),(w/2-.036,d/2-.047,z)],leaf,.00125)
    for zz in [.028,h-.028]:
        cube('Hardcover board',(0,0,zz),(w,d,.058),m,.025)
    cube('Embossed rounded spine',(0,-d/2+.039,h/2),(w-.015,.119,h-.018),m,.048)
    fy=-d/2-.022
    for xx in [-w/2+.13,w/2-.13]:
        for dx in [0,.022]:
            line('Spine bands',[(xx+dx,fy,.077),(xx+dx,fy,h-.076)],seams[i],.004)
    # Vellum covers carry an understated collector's rule.
    for zz in [.070,h-.070]:
        line('Spine fillet',[(-w/2+.19,fy+.0015,zz),(w/2-.19,fy+.0015,zz)],foils[i],.0016)
    text_start=-.49
    icon(i,text_start-.255,fy-.002,h*.50,.325,foils[i])
    ink('Stamped spine title',NAMES[i],text_start,fy-.003,h*.52,.313,pen,align='LEFT')
    # Blind-stamped frame on the broad top board.
    zz=h+.001
    line('Top board embossed frame',[(-w/2+.085,-d/2+.16,zz),(w/2-.085,-d/2+.16,zz),(w/2-.085,d/2-.083,zz),(-w/2+.085,d/2-.083,zz)],seams[i],.0028,True)
    # A single orange ribbon on the back fore-edge ties the stack to the CTA accent.
    if i<2:
        cube('Ribbon tail', (w/2-.012,-d/2+.29,h*.57),(.120,.10,.017),orange,.004)


def register(i):
    w=[1.14,1.23,1.14][i];h=1.67;d=.075
    positions=[(-1.12,.025,.0),(0,-.185,-.11),(1.15,.045,.02)]
    rotations=[(4,-11,-4),(1.5,-1.5,0),(4,11,5)]
    set_book(i,positions[i],rotations[i])
    m=[cream,sagepaper,cream][i];pen=pens[1]
    cube('Outer board',(0,d/2,0),(w+.02,.034,h+.035),cloth[i],.013)
    cube('Block of register pages',(0,.010,.004),(w-.010,d-.019,h-.012),paper,.008)
    cube('Printed register leaf',(0,-d/2,0),(w,.022,h),m,.010)
    fy=-d/2-.013; margin=w*.407
    for x in [-margin,margin]:
        line('Register margin',[(x,fy,-h*.43),(x,fy,h*.43)],rule,.0018)
    for z in [-h*.43,h*.43]:
        line('Register border',[(-margin,fy,z),(margin,fy,z)],rule,.0018)
    icon(i,0,fy-.002,.45,.292,foils[i] if i==2 else pen)
    ink('Register category',NAMES[i],0,fy-.002,.210,[.237,.19,.232][i],pen)
    for z in [.025,-.19,-.402,-.60]:
        line('Paper rules',[(-margin+.022,fy,z),(margin-.022,fy,z)],rule,.0028)
    label,value=EXAMPLES[i]
    ink('Printed field label',label.upper(),-margin+.041,fy-.002,-.080,.091,pen,align='LEFT')
    ink('Illustrative entry',value,-margin+.040,fy-.002,-.284,.176,pen,align='LEFT')


def aim(obj, target):
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()


def illuminate(name,at,power,diameter,tint):
    light=bpy.data.lights.new(name,'AREA');light.energy=power;light.shape='DISK';light.size=diameter;light.color=tint
    ob=bpy.data.objects.new(name,light);scene.collection.objects.link(ob);ob.location=at;aim(ob,(0,0,.6))


def composition(kind):
    global scene,cloth,pens,foils,seams,paper,leaf,orange,cream,sagepaper,rule
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    cloth=[material('Deep teal buckram','0B514B',.59,textured=True),material('Sage buckram','88B49D',.69,textured=True),material('Warm linen','E8D8BC',.69,textured=True)]
    paper=material('Off-white page edges','E7D8B8',.81,textured=True)
    leaf=material('Page separation','B8A88C')
    cream=material('Ivory register sheet','F8F2E3',.83,textured=True)
    sagepaper=material('Sage register sheet','CDDCCC',.80,textured=True)
    orange=material('Grosgrain ribbon','ED7B32',.57,textured=True)
    rule=material('Muted register rules','9BACA3',.88)
    pens=[material('Ivory title ink','FFF6C9',.44,.12),material('Deep teal title ink','143B34',.47),material('Brown title ink','49371F',.48)]
    foils=[material('Warm foil','ECCD79',.37,.31),material('Sage dark-green stamp','325747',.55,.04),material('Aged brass stamp','94662E',.43,.16)]
    seams=[material('Teal blind emboss','164944'),material('Sage blind emboss','769C8C'),material('Linen blind emboss','B6A68C')]
    fn={'upright':upright,'stack':stack,'registers':register}[kind]
    for i in range(3):fn(i)
    camera=bpy.data.cameras.new('Product camera')
    cam=bpy.data.objects.new('Product camera',camera);scene.collection.objects.link(cam);scene.camera=cam
    camera.type='ORTHO';camera.clip_start=.01
    look={'upright':(0,0,1.),'stack':(0,0,.72),'registers':(0,0,0)}[kind]
    delta={'upright':(2.3,-12.,2.50),'stack':(2.35,-11,3.5),'registers':(.07,-12,1.30)}[kind]
    cam.location=Vector(look)+Vector(delta);aim(cam,look)
    bpy.context.view_layer.update()
    # Fit projected art bounds to the frame while retaining registration for each pose.
    points=[]
    for ob in scene.objects:
        if ob.type in {'MESH','FONT','CURVE'}:
            points.extend(cam.matrix_world.inverted() @ (ob.matrix_world @ Vector(b)) for b in ob.bound_box)
    xs=[p.x for p in points];ys=[p.y for p in points]
    mid=Vector(((min(xs)+max(xs))/2,(min(ys)+max(ys))/2,0))
    cam.location+=cam.rotation_euler.to_quaternion() @ mid
    camera.ortho_scale=max((max(xs)-min(xs)),(max(ys)-min(ys))*1600/1100)*1.048
    illuminate('Large linen softbox',(-3.9,-5.8,7.7),575,5.0,(1,.94,.85))
    illuminate('Daylight bounce',(5,-3.2,4.0),265,5.1,(.82,.91,1))
    illuminate('Narrow backlight',(1.6,3.4,5.8),520,3.2,(1,.96,.85))
    world=bpy.data.worlds.new('Studio light');world.use_nodes=True
    world.node_tree.nodes['Background'].inputs[0].default_value=(.70,.76,.79,1)
    world.node_tree.nodes['Background'].inputs[1].default_value=.31
    scene.world=world
    scene.render.engine='CYCLES'
    scene.cycles.samples=7 if PREVIEW else 36
    scene.cycles.use_denoising=False;scene.cycles.max_bounces=3
    scene.render.film_transparent=True
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast'
    scene.render.resolution_x=1600;scene.render.resolution_y=1100
    scene.render.resolution_percentage=38 if PREVIEW else 100
    scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA'
    scene.render.filepath=str(Path('/tmp')/('corex-book-'+kind+'.png') if PREVIEW else OUT/(kind+'.png'))
    if os.environ.get('COREX_BOOK_SOURCE') == '1':
        bpy.context.preferences.filepaths.save_version=0
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT/(kind+'.blend')),compress=True)
    else:
        bpy.ops.render.render(write_still=True)


PREVIEW=os.environ.get('COREX_BOOK_PREVIEW')=='1'
for pose in (sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ('upright','stack','registers')):
    composition(pose)
