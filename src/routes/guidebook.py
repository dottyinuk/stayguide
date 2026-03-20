from flask import Blueprint, jsonify, request
from src.models.property import db, Property, GuidebookSection, MapPlace, GuestContact
from datetime import datetime

guidebook_bp = Blueprint('guidebook', __name__)

@guidebook_bp.route('/guidebook/<property_id>', methods=['GET'])
def get_guidebook(property_id):
    """Get guidebook data for a property"""
    property = Property.query.get(property_id)
    if not property:
        return jsonify({'error': 'Property not found'}), 404
    
    return jsonify(property.to_dict())

@guidebook_bp.route('/guidebook/<property_id>/sections', methods=['GET'])
def get_sections(property_id):
    """Get all sections for a property"""
    sections = GuidebookSection.query.filter_by(property_id=property_id).order_by(GuidebookSection.order).all()
    return jsonify([section.to_dict() for section in sections])

@guidebook_bp.route('/guidebook/<property_id>/places', methods=['GET'])
def get_places(property_id):
    """Get all map places for a property"""
    places = MapPlace.query.filter_by(property_id=property_id).all()
    return jsonify([place.to_dict() for place in places])

@guidebook_bp.route('/guidebook/<property_id>/search', methods=['GET'])
def search_guidebook(property_id):
    """Search guidebook content"""
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify([])
    
    property = Property.query.get(property_id)
    if not property:
        return jsonify({'error': 'Property not found'}), 404
    
    results = []
    sections = GuidebookSection.query.filter_by(property_id=property_id).all()
    
    for section in sections:
        for topic in section.topics:
            title_lower = topic.title.lower()
            content_lower = (topic.content or '').lower()
            
            if query in title_lower or query in content_lower:
                results.append({
                    'title': topic.title,
                    'content': topic.content[:200] + '...' if len(topic.content or '') > 200 else topic.content,
                    'section': section.title
                })
    
    return jsonify(results)

@guidebook_bp.route('/guidebook/<property_id>/contact', methods=['POST'])
def submit_contact(property_id):
    """Submit guest contact information"""
    data = request.json
    
    contact = GuestContact(
        property_id=property_id,
        name=data.get('name'),
        email=data.get('email'),
        phone=data.get('phone'),
        check_in_date=datetime.fromisoformat(data['checkInDate']) if data.get('checkInDate') else None,
        check_out_date=datetime.fromisoformat(data['checkOutDate']) if data.get('checkOutDate') else None
    )
    
    db.session.add(contact)
    db.session.commit()
    
    return jsonify(contact.to_dict()), 201

