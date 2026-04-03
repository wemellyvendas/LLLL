import json
import xml.etree.ElementTree as ET
import os

def tmx_to_json(tmx_path, json_path):
    tree = ET.parse(tmx_path)
    root = tree.getroot()

    # Map properties
    map_data = {
        "compressionlevel": -1,
        "height": int(root.attrib['height']),
        "infinite": False,
        "layers": [],
        "nextlayerid": int(root.attrib.get('nextlayerid', 2)) + 10,
        "nextobjectid": int(root.attrib.get('nextobjectid', 1)),
        "orientation": root.attrib['orientation'],
        "renderorder": root.attrib['renderorder'],
        "tiledversion": root.attrib['tiledversion'],
        "tileheight": int(root.attrib['tileheight']),
        "tilesets": [],
        "tilewidth": int(root.attrib['tilewidth']),
        "type": "map",
        "version": root.attrib['version'],
        "width": int(root.attrib['width'])
    }

    # Tilesets
    for ts in root.findall('tileset'):
        img = ts.find('image')
        tileset = {
            "columns": int(ts.attrib['columns']),
            "firstgid": int(ts.attrib['firstgid']),
            "image": img.attrib['source'],
            "imageheight": int(img.attrib['height']),
            "imagewidth": int(img.attrib['width']),
            "margin": 0,
            "name": ts.attrib['name'],
            "spacing": 0,
            "tilecount": int(ts.attrib['tilecount']),
            "tileheight": int(ts.attrib['tileheight']),
            "tilewidth": int(ts.attrib['tilewidth']),
            "tiles": []
        }
        # Adicionar propriedade collides aos tiles no tileset
        for i in range(tileset["tilecount"]):
            tileset["tiles"].append({
                "id": i,
                "properties": [
                    {
                        "name": "collides",
                        "type": "bool",
                        "value": True
                    }
                ]
            })
        map_data["tilesets"].append(tileset)

    # Original Layer Data
    original_layer = root.find('layer')
    data_text = original_layer.find('data').text.strip()
    data = [int(x) for x in data_text.split(',')]

    # 1. floor (tilelayer) - O chão visual
    floor_tile_layer = {
        "data": data,
        "height": map_data["height"],
        "id": 1,
        "name": "floor",
        "opacity": 1,
        "type": "tilelayer",
        "visible": True,
        "width": map_data["width"],
        "x": 0,
        "y": 0
    }
    map_data["layers"].append(floor_tile_layer)

    # 2. floorLayer (objectgroup) - Obrigatória para o WA
    floor_layer_obj = {
        "draworder": "topdown",
        "id": 2,
        "name": "floorLayer",
        "objects": [],
        "opacity": 1,
        "type": "objectgroup",
        "visible": True,
        "x": 0,
        "y": 0
    }
    map_data["layers"].append(floor_layer_obj)

    # 3. start (tilelayer) - Ponto de início
    start_data = [0] * (map_data["width"] * map_data["height"])
    # Colocar o player no primeiro tile não vazio
    for i, gid in enumerate(data):
        if gid != 0:
            start_data[i] = gid
            break
    
    start_layer = {
        "data": start_data,
        "height": map_data["height"],
        "id": 3,
        "name": "start",
        "opacity": 0, # Invisível
        "type": "tilelayer",
        "visible": True,
        "width": map_data["width"],
        "x": 0,
        "y": 0
    }
    map_data["layers"].append(start_layer)

    # 4. collisions (tilelayer) - Camada de colisão
    # Como o usuário quer colisões em paredes e mesas, vou usar os mesmos tiles da camada original.
    # No WA, se um tile tem a propriedade 'collides', ele bloqueia o movimento.
    collision_layer = {
        "data": data,
        "height": map_data["height"],
        "id": 4,
        "name": "collisions",
        "opacity": 0, # Invisível
        "type": "tilelayer",
        "visible": True,
        "width": map_data["width"],
        "x": 0,
        "y": 0
    }
    map_data["layers"].append(collision_layer)

    with open(json_path, 'w') as f:
        json.dump(map_data, f, indent=4)

tmx_to_json('/home/ubuntu/upload/SALADASIBY.tmx', '/home/ubuntu/SALADASIBY.json')
