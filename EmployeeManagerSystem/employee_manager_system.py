import ast
import os.path
import traceback
import shutil

import employee


class EmployeeManagerSystem:

    def __init__(self):
        self.is_save = False
        self.employee_list = []
        self.employee_data_file = 'employee.data'
        self.employee_data_backup_file = 'employee.back_up.data'

    def load_employee_data(self):
        """加载并读取员工数据文件"""
        emp_list = []
        try:
            if os.path.exists(self.employee_data_file):
                with open(self.employee_data_file, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    if content:
                        emp_list = ast.literal_eval(content)  # 转换为列表
                        return emp_list

            elif os.path.exists(self.employee_data_backup_file):
                with open(self.employee_data_backup_file, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    if content:
                        emp_list = ast.literal_eval(content)  # 转换为列表
                        return emp_list

            else:
                print(f"员工信息获取失败，文件{self.employee_data_file}、{self.employee_data_backup_file} 不存在")
        except Exception as e:
            print(f"员工信息获取失败：{str(e)}")
            traceback.print_exc()

        return emp_list

    @staticmethod
    def input_employee_info():
        """输入员工信息"""
        name = input('请输入员工姓名：')
        age = input('请输入员工年龄：')
        age = int(age)
        gender = input('请输入员工性别：')
        salary = input('请输入员工工资：')
        salary = float(salary)
        phone_number = input('请输入员工电话号码：')
        is_resign = input('请确认员工是否离职，1代表已经离职，0代表在职：')
        is_resign = int(is_resign)

        return name, age, gender, salary, phone_number, is_resign

    def add_employee(self):
        """添加一个员工信息"""
        name, age, gender, salary, phone_number, is_resign = self.input_employee_info()
        employee_info = employee.Employee(name, age, gender, salary, phone_number, is_resign)
        self.employee_list.append(employee_info)
        print(f'{employee_info}')
        print('员工信息添加成功！')

    def remove_employee(self):
        """删除一个员工信息"""
        name = input('请输入员工姓名：')
        for emp in self.employee_list:
            if emp.name == name:
                self.employee_list.remove(emp)
                print(f'{emp}')
                print('员工信息删除成功！')
                break
        else:
            print('未找到该员工信息!')

    def modify_employee(self):
        """修改员工信息"""
        name = input("请输入需要修改员工姓名：")
        for emp in self.employee_list:
            if emp.name == name:
                new_name = input('请输入更改后的姓名：')
                new_age = input('请输入更改后的年龄：')
                new_gender = input('请输入更改后的性别：')
                new_salary = input('请输入更改后的工资：')
                new_phone = input('请输入更改后的电话号码：')
                new_is_resign = input('请输入更改后的工作状态，1表示已经离职，0表示在职：')

                new_name = new_name if new_name != '' else emp.name
                new_age = int(new_age) if new_age != '' and new_age.isdigit() else emp.age
                new_gender = new_gender if new_gender != '' else emp.gender
                new_salary = float(new_salary) if new_salary != '' and isinstance(new_salary, float) else emp.salary
                new_phone = new_phone if new_phone != '' else emp.phone_number
                new_is_resign = int(new_is_resign) if new_is_resign != '' and new_is_resign.isdigit() else emp.is_resign

                employee_new_info = employee.Employee(new_name, new_age, new_gender, new_salary, new_phone,
                                                      new_is_resign)
                self.employee_list.append(employee_new_info)
                print(f'{employee_new_info}')
                print('员工信息修改成功！')
                self.employee_list.remove(emp)  # 删除原信息
                break
        else:
            print('未找到该员工信息!')

    def search_employee(self):
        """查询员工信息"""
        name = input('请输入需要查询的员工姓名：')
        for emp in self.employee_list:
            if emp.name == name:
                print(f'{emp}')
                break
        else:
            print('未找到该员工信息!')

    def save_data(self):
        """保存员工信息"""
        try:
            # 创建临时文件，将员工信息写入临时文件
            tmp_file = self.employee_data_file + '.tmp'
            with open(tmp_file, 'w', encoding='utf-8') as f:
                new_list = [emp.to_dict() for emp in self.employee_list]
                f.write(f'{new_list}\n')

            # 院子替换文件
            if os.path.exists(self.employee_data_file):
                os.remove(self.employee_data_file)
            os.rename(tmp_file, self.employee_data_file)
            self.is_save = True
        except Exception as e:
            self.is_save = False
            print(f'保存员工信息失败：{str(e)}')
            traceback.print_exc()

    def save_data_and_backup(self):
        """保存员工信息
            1、先把原来的数据文件备份（如果已经存在备份文件，则把备份文件删除）
            2、创建新文件
            3、写入数据
            4、关闭文件流
        """
        try:
            if os.path.exists(self.employee_data_backup_file):
                os.remove(self.employee_data_backup_file)

            self.save_data()
            shutil.copyfile(self.employee_data_file, self.employee_data_backup_file)
            print(f'保存员工信息成功！')
        except Exception as e:
            print(f'备份员工信息失败：{str(e)}')

    def get_all_employees(self):
        """获取所有员工信息"""
        emps = self.load_employee_data()
        if emps:
            print("所有员工信息如下：")
            for i, emp in enumerate(emps, 1):
                print(f"{i}: {emp}")
        else:
            print("暂无员工信息！")

    def exit_and_save(self):
        """退出系统并保存数据"""
        if not self.is_save:
            self.save_data_and_backup()
        print("感谢使用员工管理系统！再见")
        exit()

    @staticmethod
    def welcome():
        """欢迎界面"""
        print('*' * 50)
        print('欢迎使用员工管理系统')
        print('1. 添加员工信息')
        print('2. 删除员工信息')
        print('3. 修改单个员工信息')
        print('4. 查询单个员工信息')
        print('5. 获取所有员工信息')
        print('6. 保存员工信息')
        print('7. 退出系统并保存数据')
        menu_num = input('请输入您要选择的功能编号：')
        return int(menu_num)

    def main(self):
        """主程序入口"""
        while True:
            menu_num = self.welcome()
            print("-" * 50)
            menu_num = int(menu_num)
            if menu_num == 7:
                self.exit_and_save()
                break
            elif menu_num == 1:
                self.add_employee()
            elif menu_num == 2:
                self.remove_employee()
            elif menu_num == 3:
                self.modify_employee()
            elif menu_num == 4:
                self.search_employee()
            elif menu_num == 5:
                self.get_all_employees()
            elif menu_num == 6:
                self.save_data_and_backup()
            else:
                print('请输入有效菜单数字')


if __name__ == '__main__':
    employee_manager_system = EmployeeManagerSystem()
    try:
        employee_manager_system.main()
    except Exception as e:
        print(traceback.format_exc())
        print(f'程序发生错误：{str(e)}')
