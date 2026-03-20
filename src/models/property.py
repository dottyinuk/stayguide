from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Property(db.Model):
    __tablename__ = 'properties'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    address = db.Column(db.String(500))
    description = db.Column(db.Text)
    host_name = db.Column(db.String(100))
    host_photo_url = db.Column(db.String(500))
    host_email = db.Column(db.String(100))
    host_phone = db.Column(db.String(50))
    host_whatsapp = db.Column(db.String(50))
    wifi_password = db.Column(db.String(100))
    check_in_time = db.Column(db.String(20))
    check_out_time = db.Column(db.String(20))
    hero_image_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    sections = db.relationship('GuidebookSection', backref='property', lazy=True, cascade='all, delete-orphan')
    places = db.relationship('MapPlace', backref='property', lazy=True, cascade='all, delete-orphan')
    contacts = db.relationship('GuestContact', backref='property', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'address': self.address,
            'description': self.description,
            'hostName': self.host_name,
            'hostPhoto': self.host_photo_url,
            'hostEmail': self.host_email,
            'hostPhone': self.host_phone,
            'hostWhatsApp': self.host_whatsapp,
            'wifiPassword': self.wifi_password,
            'checkIn': self.check_in_time,
            'checkOut': self.check_out_time,
            'heroImage': self.hero_image_url,
            'createdAt': self.created_at.isoformat() if self.created_at else None,
            'updatedAt': self.updated_at.isoformat() if self.updated_at else None
        }


class GuidebookSection(db.Model):
    __tablename__ = 'guidebook_sections'
    
    id = db.Column(db.Integer, primary_key=True)
    property_id = db.Column(db.Integer, db.ForeignKey('properties.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    icon = db.Column(db.String(50))
    color = db.Column(db.String(50))
    order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    topics = db.relationship('GuidebookTopic', backref='section', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'propertyId': self.property_id,
            'title': self.title,
            'icon': self.icon,
            'color': self.color,
            'order': self.order,
            'topics': [topic.to_dict() for topic in self.topics]
        }


class GuidebookTopic(db.Model):
    __tablename__ = 'guidebook_topics'
    
    id = db.Column(db.Integer, primary_key=True)
    section_id = db.Column(db.Integer, db.ForeignKey('guidebook_sections.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text)
    order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'sectionId': self.section_id,
            'title': self.title,
            'content': self.content,
            'order': self.order
        }


class MapPlace(db.Model):
    __tablename__ = 'map_places'
    
    id = db.Column(db.Integer, primary_key=True)
    property_id = db.Column(db.Integer, db.ForeignKey('properties.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50))
    description = db.Column(db.Text)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    address = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'propertyId': self.property_id,
            'name': self.name,
            'category': self.category,
            'description': self.description,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'address': self.address
        }


class GuestContact(db.Model):
    __tablename__ = 'guest_contacts'
    
    id = db.Column(db.Integer, primary_key=True)
    property_id = db.Column(db.Integer, db.ForeignKey('properties.id'), nullable=False)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(50))
    check_in_date = db.Column(db.Date)
    check_out_date = db.Column(db.Date)
    accessed_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'propertyId': self.property_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'checkInDate': self.check_in_date.isoformat() if self.check_in_date else None,
            'checkOutDate': self.check_out_date.isoformat() if self.check_out_date else None,
            'accessedAt': self.accessed_at.isoformat() if self.accessed_at else None
        }

