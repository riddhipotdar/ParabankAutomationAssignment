valid_user = {
    "first_name": "Riddhi",
    "last_name": "Potdar",
    "address": "SB Road",
    "city": "Pune",
    "state": "MH",
    "zip": "411001",
    "phone": "9999999999",
    "ssn": "123456789",
    "username": "riddhi_user_5",
    "password": "Password123"
}

duplicate_user = {
    **valid_user,
    "username": "riddhi_user_1"
}

missing_field_user = {
    **valid_user,
    "city": "",
    "password":"",

}

incorrect_username = {
    "username": "error_user"
}

payee_user= {
    "payee_name": "Payee Name",
    "address": "420 Bedford Street",
    "city": "Pune",
    "state": "Maharashtra",
    "zip": "411001",
    "phone": "9999999999",
    "account": "12345",
    "verify_account": "12345",
    "amount_to_transfer": "100"
}

invalid_payee_user = {
    **payee_user,
    "amount_to_transfer": "xyz"
}
