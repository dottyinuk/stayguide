import os
import sys
# DON'T CHANGE THIS !!!
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, send_from_directory
from flask_cors import CORS
from src.models.property import db
from src.routes.guidebook import guidebook_bp
from src.routes.admin import admin_bp

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'static'))
app.config['SECRET_KEY'] = 'stayguide-secret-key-2025'

# Enable CORS for development
CORS(app)

# Register blueprints
app.register_blueprint(guidebook_bp, url_prefix='/api')
app.register_blueprint(admin_bp, url_prefix='/api')

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()
    
    # Create demo data if database is empty
    from src.models.property import Property, GuidebookSection, GuidebookTopic, MapPlace
    
    if Property.query.count() == 0:
        # Create demo property
        demo_property = Property(
            name='Beach Retreat',
            address='6 Example Close, Kommetjie, Western Cape 7576 ZA',
            description='A beautiful beachfront property with stunning ocean views',
            host_name='Jane Cartwright',
            host_photo_url='https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=200&h=200&fit=crop',
            host_email='jane.cartwright@stayguide.com',
            host_phone='123.456.7890',
            host_whatsapp='+441234567890',
            wifi_password='BeachLife2025',
            check_in_time='3:00 PM',
            check_out_time='11:00 AM',
            hero_image_url='https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?w=1200&h=800&fit=crop'
        )
        db.session.add(demo_property)
        db.session.commit()
        
        # Create demo sections and topics
        welcome_section = GuidebookSection(
            property_id=demo_property.id,
            title='Welcome',
            icon='hand',
            color='bg-pink-100 text-pink-600',
            order=1
        )
        db.session.add(welcome_section)
        db.session.commit()
        
        welcome_topic = GuidebookTopic(
            section_id=welcome_section.id,
            title='A warm welcome to you!',
            content='This guide has all the information you need for your stay with us. Relax, unwind, and have fun planning your stay!',
            order=1
        )
        db.session.add(welcome_topic)
        
        # Create demo map places
        places_data = [
            {'name': 'The Ocean View Restaurant', 'category': 'restaurants', 'address': '123 Beach Road', 'lat': -34.1367, 'lng': 18.3206},
            {'name': 'Café Latte', 'category': 'coffee', 'address': '789 Main Street', 'lat': -34.1350, 'lng': 18.3190},
            {'name': 'Fresh Market', 'category': 'grocery', 'address': '321 Market Square', 'lat': -34.1400, 'lng': 18.3250},
        ]
        
        for place_data in places_data:
            place = MapPlace(
                property_id=demo_property.id,
                name=place_data['name'],
                category=place_data['category'],
                address=place_data['address'],
                latitude=place_data['lat'],
                longitude=place_data['lng']
            )
            db.session.add(place)
        
        db.session.commit()
        print("Demo data created successfully!")

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
        return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        else:
            return "index.html not found", 404


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)

