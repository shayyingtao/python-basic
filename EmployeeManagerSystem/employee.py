class Employee:
    """员工信息类"""

    def __init__(self, name, age, gender, salary, phone_number, is_resign=0):
        self.name = name
        self.age = age
        self.gender = gender
        self.salary = salary
        self.phone_number = phone_number
        self.is_resign = False if is_resign == 0 else True  # 0表示未离职，1表示已离职

    def __str__(self):
        return f'员工信息：\n姓名：{self.name}\t年龄：{self.age}\t性别：{self.gender}\t工资：{self.salary}\t电话号码：{self.phone_number}\t是否离职：{self.is_resign}'

    def to_dict(self):
        return self.__dict__


if __name__ == '__main__':
    employee = Employee('张三', 18, '男', 5000, '12345678901', 0)
    print(employee.to_dict())
