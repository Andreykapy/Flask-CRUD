from flask import Flask, jsonify, request


app = Flask(__name__)

default_user = [{'id': 1, 'name': 'Alex', 'age': 22, 'gender': 'M'}]


class Users:
    def __init__(self, name,age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def new_id(self):
        return default_user[-1]['id'] + 1 if default_user else 1

    def to_dict(self):
        return {
            'id': self.new_id(),
            'name': self.name,
            'age': self.age,
            'gender': self.gender
        }

    def write_users(self):
        return self.name, self.age, self.gender


@app.route('/users', methods = ['GET'])
def get_users():
    return jsonify(default_user), 200


@app.route('/users/<int:user_id>', methods = ['GET'])
def get_user(user_id):
    for user in default_user:
        if user['id'] == user_id:
            return jsonify(user), 200

    return jsonify({'Error':'No data found'}), 404


@app.route('/users', methods = ["POST"])
def new_users():
    data = request.get_json()
    new_user = Users(data['name'], data['age'], data['gender'])
    default_user.append(new_user.to_dict())
    return jsonify(default_user), 201


@app.route('/users/<int:user_id>', methods = ["DELETE"])
def delete_user(user_id):
    for user in default_user:
        if user['id'] == user_id:
            default_user.remove(user)
            return jsonify(user), 201

    return {'error': 'systax error'}, 404


@app.route('/users/<int:user_id>', methods = ["PUT"])
def put_users(user_id):
    data = request.get_json()

    for i in default_user:
        if i['id'] == user_id:
            if "name" in data:
                i['name'] = data['name']
            if "age" in data:
                i['age'] = data['age']
            if "gender" in data:
                i['gender'] = data['gender']
            return jsonify(i), 200

    return {'error': 'systax error'}, 404


if __name__ == '__main__':
    app.run(debug=True)

