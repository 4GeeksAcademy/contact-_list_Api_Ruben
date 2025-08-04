from flask import Blueprint, jsonify, request

contacts_bp = Blueprint('contacts',__name__)

conatct_list=[
    {
        "id": 1,
        "name":"Manolo",
        "phone":"546584685465"
    },
    {
        "id": 2,
        "name":"Sergio",
        "phone":"6584685465"
    }
]

contacts_id= 3

#decorador
@contacts_bp.route('/contacts', methods={"GET"} )
def show_contact():
    return jsonify(conatct_list),200

@contacts_bp.route('/contacts/<int:id>',methods={"GET"})
def show_one_contact(id):
    for contact in conatct_list:
        if id == contact["id"] :
            return jsonify(contact),200
    return jsonify({"Error": "contacto no existe"}),404

@contacts_bp.route('/contacts', methods={"POST"})
def create_contact():
    global contacts_id
    data=request.get_json()
    #request = get
    name = data.get("name")
    phone = data.get("phone")
    if not name or not phone:
        return jsonify({"Error":"falta por completar name y/o phone"}),422
    new_contact={
        "id": contacts_id,
        "name":name ,
        "phone":phone
    }
    conatct_list.append(new_contact)
    contacts_id+=1
    return jsonify({"msg": "Contact created"}),201

@contacts_bp.route('/contacts/<int:id>', methods={"DELETE"})
def delete_contact(id):
    for contact in conatct_list:
        if id == contact['id']:
            conatct_list.remove(contact)
            return jsonify({"msg":"Contact deleted","contact":contact}),202
    return jsonify({"msg":"El contacto no existe"}),422

@contacts_bp.route('/contacts/<int:id>', methods={"PUT"})
def update_cantact(id):

    data=request.get_json()
   
    for contact in conatct_list:
        if id == contact['id']:
            contact.update(data)
            
            return jsonify({"msg":"Contacto actualizado","contact":contact}),202
    return jsonify({"msg":"El contacto no existe"}),422
