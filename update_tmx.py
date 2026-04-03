import xml.etree.ElementTree as ET

def update_tmx(input_path, output_path):
    tree = ET.parse(input_path)
    root = tree.getroot()
    
    # Atualizar nextlayerid
    root.attrib['nextlayerid'] = '10'
    
    # Obter dados da camada original
    original_layer = root.find('layer')
    data_element = original_layer.find('data')
    data_text = data_element.text.strip()
    
    # Renomear camada original para 'floor'
    original_layer.attrib['name'] = 'floor'
    original_layer.attrib['id'] = '1'
    
    # Criar camada 'floorLayer' (objectgroup)
    floor_layer_obj = ET.Element('objectgroup', {
        'id': '2',
        'name': 'floorLayer'
    })
    root.append(floor_layer_obj)
    
    # Criar camada 'start' (tilelayer)
    # Vamos colocar o player no primeiro tile não vazio
    data_list = data_text.split(',')
    start_data_list = ['0'] * len(data_list)
    for i, val in enumerate(data_list):
        if val.strip() != '0':
            start_data_list[i] = val.strip()
            break
    
    start_layer = ET.Element('layer', {
        'id': '3',
        'name': 'start',
        'width': root.attrib['width'],
        'height': root.attrib['height'],
        'opacity': '0'
    })
    start_data = ET.SubElement(start_layer, 'data', {'encoding': 'csv'})
    start_data.text = '\n' + ','.join(start_data_list) + '\n'
    root.append(start_layer)
    
    # Criar camada 'collisions' (tilelayer)
    collision_layer = ET.Element('layer', {
        'id': '4',
        'name': 'collisions',
        'width': root.attrib['width'],
        'height': root.attrib['height'],
        'opacity': '0'
    })
    collision_data = ET.SubElement(collision_layer, 'data', {'encoding': 'csv'})
    collision_data.text = '\n' + data_text + '\n'
    root.append(collision_layer)
    
    # Adicionar propriedade 'collides' ao tileset
    tileset = root.find('tileset')
    # Para simplificar, vamos assumir que todos os tiles no tileset podem colidir
    # O Work Adventure olha para a propriedade 'collides' no tile do tileset
    for i in range(int(tileset.attrib['tilecount'])):
        tile = ET.SubElement(tileset, 'tile', {'id': str(i)})
        properties = ET.SubElement(tile, 'properties')
        ET.SubElement(properties, 'property', {
            'name': 'collides',
            'type': 'bool',
            'value': 'true'
        })

    tree.write(output_path, encoding='UTF-8', xml_declaration=True)

update_tmx('/home/ubuntu/upload/SALADASIBY.tmx', '/home/ubuntu/SALADASIBY_updated.tmx')
