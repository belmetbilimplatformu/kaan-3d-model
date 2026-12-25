"""Her şeyi üretir: python doku.py ; blender -b --factory-startup --python uret.py -> ../model ve ../gorseller"""
import bpy,sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kaan
from mathutils import Vector
K=kaan.K; M=K+'/../model'; R=K+'/../gorseller'; hiz='--hizli' in sys.argv
def sahne(): bpy.ops.wm.read_factory_settings(use_empty=True)
def birlestir(kok,ad):
    dg=bpy.context.evaluated_depsgraph_get(); ob=[]
    for o in list(kok.children): me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; ob.append(o)
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in ob]; bpy.context.view_layer.objects.active=ob[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=ad; o.parent=None; bpy.data.objects.remove(kok); return o
def isik(r,g,b,c):
    l=bpy.data.lights.new('l','AREA'); l.energy=g; l.size=b; l.color=c; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=r; o.rotation_euler=(-Vector(r)).to_track_quat('-Z','Y').to_euler()
def cek(ad,r,lens,w,h,hed=(0,0,0),sp=128):
    s=bpy.context.scene; s.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type!='CPU') for d in p.devices]
    s.cycles.device='GPU'; s.cycles.denoiser='OPTIX'; s.cycles.samples=sp; s.cycles.use_denoising=True; s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=r; o.rotation_euler=(Vector(hed)-Vector(r)).to_track_quat('-Z','Y').to_euler(); s.camera=o; s.render.filepath=f'{R}/{ad}.png'; bpy.ops.render.render(write_still=True)
def studyo(alt=False):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); b.inputs[0].default_value=(.010,.004,.006,1); b.inputs[1].default_value=1
    z=-1 if alt else 1; isik((8,-16,17*z),7000,9,(1,.96,.92)); isik((-20,12,7*z),2600,6,(1,.10,.08)); isik((16,16,5*z),3500,6,(.70,.82,1)); isik((-6,-20,-3*z),1200,8,(.9,.92,1))
for ad,oy in(('kaan',False),('kaan_oyuncak',True)):
    sahne(); o=birlestir(kaan.kur('kok',oy),ad); o.data.name=ad
    if oy: o.scale=(.40/.40,.47/.40,.62/.40); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    print(ad,'yüz',len(o.data.polygons),'ölçü',[round(v,2) for v in o.dimensions])
    bpy.ops.export_scene.gltf(filepath=f'{M}/{ad}.glb',use_selection=True,export_image_format='JPEG',export_jpeg_quality=92)
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=f'{M}/{ad}.blend',compress=True)
    studyo()
    if not oy:
        cek('1_ust',(18,-20,12),42,1920,1080,(-.2,0,.3)); cek('hikaye_ham',(19,-22,17),31,1080,1920,(.2,0,.2))
        for l in [x for x in bpy.data.objects if x.type=='LIGHT']: bpy.data.objects.remove(l)
        studyo(True); cek('2_alt',(9,-14,-20),36,1920,1080,(-.6,0,0))
    else:
        cek('3_oyuncak',(19,-22,14),40,1920,1080,(-.5,0,0))
        for l in [x for x in bpy.data.objects if x.type in('LIGHT','CAMERA')]: bpy.data.objects.remove(l)
        r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.07; q=o.modifiers.new('d','DECIMATE'); q.ratio=.35; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='d')
        import bmesh; b=bmesh.new(); b.from_mesh(o.data); print('STL kapalı mı:',all(e.is_manifold for e in b.edges),'yüz',len(b.faces)); b.free()
        o.scale=(150/o.dimensions.x,)*3; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); bpy.ops.wm.stl_export(filepath=f'{M}/{ad}_15cm.stl',export_selected_objects=True); print('STL mm',[round(v,1) for v in o.dimensions])
