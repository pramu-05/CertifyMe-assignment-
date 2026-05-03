from flask import Blueprint, request, jsonify
from models import db, Opportunity

opportunity = Blueprint('opportunity', __name__)

# Get all
@opportunity.route('/opportunities/<int:admin_id>', methods=['GET'])
def get_opportunities(admin_id):
    data = Opportunity.query.filter_by(admin_id=admin_id).all()

    result = []
    for o in data:
        result.append({
            'id': o.id,
            'name': o.name,
            'category': o.category,
            'duration': o.duration,
            'start_date': o.start_date,
            'description': o.description,
            'skills': o.skills,
            'future_opportunities': o.future_opportunities,
            'max_applicants': o.max_applicants
        })

    return jsonify(result)


# Add
@opportunity.route('/opportunities', methods=['POST'])
def add_opportunity():
    data = request.json

    new_op = Opportunity(**data)

    db.session.add(new_op)
    db.session.commit()

    return jsonify({'message': 'Added successfully'})


# Update
@opportunity.route('/opportunities/<int:id>', methods=['PUT'])
def update_opportunity(id):
    op = Opportunity.query.get(id)

    data = request.json

    for key in data:
        setattr(op, key, data[key])

    db.session.commit()

    return jsonify({'message': 'Updated'})


# Delete
@opportunity.route('/opportunities/<int:id>', methods=['DELETE'])
def delete_opportunity(id):
    op = Opportunity.query.get(id)

    db.session.delete(op)
    db.session.commit()

    return jsonify({'message': 'Deleted'})