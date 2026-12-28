def get_sftp():
    print("sftp를 실행합니다.")

def regist(name, age, *args):
    print(f'name: {name}')
    print(f'age: {age}')
    print(f'etc: {args}')


def regist2(name, age, *args, **kwargs):
    print(f'name: {name}')
    print(f'age: {age}')
    print(f'etc: {args}')
    email = kwargs.get('email', None)
    phone = kwargs.get('phone', None)
    if email:
        print(f'email: {email}')
    if phone:
        print(f'phone: {phone}')
        