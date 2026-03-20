from flask import Blueprint, jsonify, request
from src.models.property import db, Property, GuidebookSection, GuidebookTopic, MapPlace, GuestContact
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

# Properties
@admin_bp.route('/properties', methods=['GET'])
def get_properties():
    """Get all properties"""
    properties = Property.query.all()
    return jsonify([prop.to_dict() for prop in properties])

@admin_bp.route('/properties', methods=['POST'])
def create_property():
    """Create a new property"""
    data = request.json
    
    property = Property(
        name=data['name'],
        address=data.get('address'),
        description=data.get('description'),
        host_name=data.get('hostName'),
        host_photo_url=data.get('hostPhoto'),
        host_email=data.get('hostEmail'),
        host_phone=data.get('hostPhone'),
        host_whatsapp=data.get('hostWhatsApp'),
        wifi_password=data.get('wifiPassword'),
        check_in_time=data.get('checkIn'),
        check_out_time=data.get('checkOut'),
        hero_image_url=data.get('heroImage')
    )
    
    db.session.add(property)
    db.session.commit()
    
    return jsonify(property.to_dict()), 201

@admin_bp.route('/properties/<int:property_id>', methods=['GET'])
def get_property(property_id):
    """Get a specific property"""
    property = Property.query.get(property_id)
    if not property:
        return jsonify({'error': 'Property not found'}), 404
    return jsonify(property.to_dict())

@admin_bp.route('/properties/<int:property_id>', methods=['PUT'])
def update_property(property_id):
    """Update a property"""
    property = Property.query.get(property_id)
    if not property:
        return jsonify({'error': 'Property not found'}), 404
    
    data = request.json
    property.name = data.get('name', property.name)
    property.address = data.get('address', property.address)
    property.description = data.get('description', property.description)
    property.host_name = data.get('hostName', property.host_name)
    property.host_photo_url = data.get('hostPhoto', property.host_photo_url)
    property.host_email = data.get('hostEmail', property.host_email)
    property.host_phone = data.get('hostPhone', property.host_phone)
    property.host_whatsapp = data.get('hostWhatsApp', property.host_whatsapp)
    property.wifi_password = data.get('wifiPassword', property.wifi_password)
    property.check_in_time = data.get('checkIn', property.check_in_time)
    property.check_out_time = data.get('checkOut', property.check_out_time)
    property.hero_image_url = data.get('heroImage', property.hero_image_url)
    property.updated_at = datetime.utcnow()
    
    db.session.commit()
    return jsonify(property.to_dict())

@admin_bp.route('/properties/<int:property_id>', methods=['DELETE'])
def delete_property(property_id):
    """Delete a property"""
    property = Property.query.get(property_id)
    if not property:
        return jsonify({'error': 'Property not found'}), 404
    
    db.session.delete(property)
    db.session.commit()
    return jsonify({'message': 'Property deleted'}), 200

# Sections
@admin_bp.route('/properties/<int:property_id>/sections', methods=['GET'])
def get_property_sections(property_id):
    """Get all sections for a property"""
    sections = GuidebookSection.query.filter_by(property_id=property_id).order_by(GuidebookSection.order).all()
    return jsonify([section.to_dict() for section in sections])

@admin_bp.route('/properties/<int:property_id>/sections', methods=['POST'])
def create_section(property_id):
    """Create a new section"""
    data = request.json
    
    section = GuidebookSection(
        property_id=property_id,
        title=data['title'],
        icon=data.get('icon'),
        color=data.get('color'),
        order=data.get('order', 0)
    )
    
    db.session.add(section)
    db.session.commit()
    
    return jsonify(section.to_dict()), 201

@admin_bp.route('/sections/<int:section_id>', methods=['PUT'])
def update_section(section_id):
    """Update a section"""
    section = GuidebookSection.query.get(section_id)
    if not section:
        return jsonify({'error': 'Section not found'}), 404
    
    data = request.json
    section.title = data.get('title', section.title)
    section.icon = data.get('icon', section.icon)
    section.color = data.get('color', section.color)
    section.order = data.get('order', section.order)
    
    db.session.commit()
    return jsonify(section.to_dict())

@admin_bp.route('/sections/<int:section_id>', methods=['DELETE'])
def delete_section(section_id):
    """Delete a section"""
    section = GuidebookSection.query.get(section_id)
    if not section:
        return jsonify({'error': 'Section not found'}), 404
    
    db.session.delete(section)
    db.session.commit()
    return jsonify({'message': 'Section deleted'}), 200

# Topics
@admin_bp.route('/sections/<int:section_id>/topics', methods=['GET'])
def get_section_topics(section_id):
    """Get all topics for a section"""
    topics = GuidebookTopic.query.filter_by(section_id=section_id).order_by(GuidebookTopic.order).all()
    return jsonify([topic.to_dict() for topic in topics])

@admin_bp.route('/sections/<int:section_id>/topics', methods=['POST'])
def create_topic(section_id):
    """Create a new topic"""
    data = request.json
    
    topic = GuidebookTopic(
        section_id=section_id,
        title=data['title'],
        content=data.get('content'),
        order=data.get('order', 0)
    )
    
    db.session.add(topic)
    db.session.commit()
    
    return jsonify(topic.to_dict()), 201

@admin_bp.route('/topics/<int:topic_id>', methods=['PUT'])
def update_topic(topic_id):
    """Update a topic"""
    topic = GuidebookTopic.query.get(topic_id)
    if not topic:
        return jsonify({'error': 'Topic not found'}), 404
    
    data = request.json
    topic.title = data.get('title', topic.title)
    topic.content = data.get('content', topic.content)
    topic.order = data.get('order', topic.order)
    
    db.session.commit()
    return jsonify(topic.to_dict())

@admin_bp.route('/topics/<int:topic_id>', methods=['DELETE'])
def delete_topic(topic_id):
    """Delete a topic"""
    topic = GuidebookTopic.query.get(topic_id)
    if not topic:
        return jsonify({'error': 'Topic not found'}), 404
    
    db.session.delete(topic)
    db.session.commit()
    return jsonify({'message': 'Topic deleted'}), 200

# Map Places
@admin_bp.route('/properties/<int:property_id>/places', methods=['GET'])
def get_property_places(property_id):
    """Get all places for a property"""
    places = MapPlace.query.filter_by(property_id=property_id).all()
    return jsonify([place.to_dict() for place in places])

@admin_bp.route('/properties/<int:property_id>/places', methods=['POST'])
def create_place(property_id):
    """Create a new place"""
    data = request.json
    
    place = MapPlace(
        property_id=property_id,
        name=data['name'],
        category=data.get('category'),
        description=data.get('description'),
        latitude=data.get('latitude'),
        longitude=data.get('longitude'),
        address=data.get('address')
    )
    
    db.session.add(place)
    db.session.commit()
    
    return jsonify(place.to_dict()), 201

@admin_bp.route('/places/<int:place_id>', methods=['PUT'])
def update_place(place_id):
    """Update a place"""
    place = MapPlace.query.get(place_id)
    if not place:
        return jsonify({'error': 'Place not found'}), 404
    
    data = request.json
    place.name = data.get('name', place.name)
    place.category = data.get('category', place.category)
    place.description = data.get('description', place.description)
    place.latitude = data.get('latitude', place.latitude)
    place.longitude = data.get('longitude', place.longitude)
    place.address = data.get('address', place.address)
    
    db.session.commit()
    return jsonify(place.to_dict())

@admin_bp.route('/places/<int:place_id>', methods=['DELETE'])
def delete_place(place_id):
    """Delete a place"""
    place = MapPlace.query.get(place_id)
    if not place:
        return jsonify({'error': 'Place not found'}), 404
    
    db.session.delete(place)
    db.session.commit()
    return jsonify({'message': 'Place deleted'}), 200

# Guest Contacts
@admin_bp.route('/properties/<int:property_id>/contacts', methods=['GET'])
def get_property_contacts(property_id):
    """Get all guest contacts for a property"""
    contacts = GuestContact.query.filter_by(property_id=property_id).order_by(GuestContact.accessed_at.desc()).all()
    return jsonify([contact.to_dict() for contact in contacts])

