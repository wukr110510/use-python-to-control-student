import json
import os
import uuid


class Student:
    def __init__(self, student_id, name, age, sex, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.sex = sex
        self.grade = grade
        self.scores = {}  # 存储学生成绩

    def add_score(self, subject, score):
        self.scores[subject] = score

    def modify_score(self, subject, new_score):
        if subject in self.scores:
            self.scores[subject] = new_score
        else:
            print(f"该学生没有{subject}科目的成绩记录")

    def delete_score(self, subject):
        if subject in self.scores:
            del self.scores[subject]
        else:
            print(f"该学生没有{subject}科目的成绩记录")

    def show_scores(self):
        print(f"\n学生 {self.name} 的成绩单：")
        print("-" * 40)
        if self.scores:
            for subject, score in self.scores.items():
                print(f"{subject}: {score}")
            total = sum(self.scores.values())
            average = total / len(self.scores)
            print("-" * 40)
            print(f"总分: {total:.2f}  平均分: {average:.2f}")
        else:
            print("暂无成绩记录")
        print("-" * 40)


class StudentManageSystem:
    def __init__(self):
        self.student_list = []
        self.load_students()

    def load_students(self):
        """从JSON文件加载所有学生数据（包括成绩）"""
        try:
            if os.path.exists("students.json"):
                with open("students.json", "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for item in data:
                        stu = Student(
                            student_id=item["student_id"],
                            name=item["name"],
                            age=item["age"],
                            sex=item["sex"],
                            grade=item["grade"]
                        )
                        stu.scores = item.get("scores", {})
                        self.student_list.append(stu)
                print(f"成功加载 {len(self.student_list)} 名学生数据")
        except Exception as e:
            print(f"加载数据失败: {e}")
            self.student_list = []

    def save_students(self):
        """保存所有学生数据到JSON文件（包括成绩）"""
        try:
            data = []
            for student in self.student_list:
                data.append({
                    "student_id": student.student_id,
                    "name": student.name,
                    "age": student.age,
                    "sex": student.sex,
                    "grade": student.grade,
                    "scores": student.scores
                })
            with open("students.json", "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print("数据已保存到文件")
        except Exception as e:
            print(f"保存数据失败: {e}")

    def show_menu(self):
        print("\n" + "=" * 40)
        print("学生管理系统")
        print("作者：吴柯睿")
        print("=" * 40)
        print("1. 添加学生")
        print("2. 修改学生信息")
        print("3. 删除学生")
        print("4. 显示所有学生")
        print("5. 查询学生")
        print("6. 成绩管理")
        print("7. 查看成绩单")
        print("8. 保存数据")
        print("9. 退出系统")
        print("=" * 40)

        try:
            choice = int(input("请选择操作 (1-9): "))
            if 1 <= choice <= 9:
                return choice
            else:
                print("输入无效，请输入1-9的数字")
                return self.show_menu()
        except ValueError:
            print("输入错误，请输入数字")
            return self.show_menu()
        except (EOFError, KeyboardInterrupt):
            print("\n程序将退出")
            return 9

    def add_student(self):
        """添加学生（包含输入验证和唯一ID生成）"""
        try:
            print("\n--- 添加新学生 ---")
            name = input('姓名: ').strip()
            if not name:
                print("姓名不能为空")
                return

            try:
                age = int(input('年龄: '))
                if age <= 0 or age > 100:
                    print("年龄必须在1-100之间")
                    return
            except ValueError:
                print("错误：年龄必须是数字")
                return

            sex = input('性别: ').strip()
            grade = input('年级: ').strip()

            # 生成唯一ID
            student_id = str(uuid.uuid4())[:8]
            stu = Student(student_id, name, age, sex, grade)
            self.student_list.append(stu)
            self.save_students()
            print(f"成功添加学生 {name} (ID: {student_id})")
        except Exception as e:
            print(f"添加失败: {e}")

    def find_student_by_id(self, student_id):
        """通过ID查找学生"""
        for student in self.student_list:
            if student.student_id == student_id:
                return student
        return None

    def find_student_by_name(self, name):
        """通过姓名查找学生"""
        results = []
        for student in self.student_list:
            if name.lower() in student.name.lower():
                results.append(student)
        return results

    def show_all_student(self):
        """显示所有学生信息"""
        if not self.student_list:
            print("当前没有学生信息")
            return

        print("\n--- 所有学生信息 ---")
        print(f"{'ID':<10}{'姓名':<8}{'年龄':<6}{'性别':<6}{'年级':<8}")
        print("-" * 50)
        for student in self.student_list:
            print(f"{student.student_id:<10}{student.name:<8}{student.age:<6}{student.sex:<6}{student.grade:<8}")
        input("\n按回车键继续...")

    def modify_student(self):
        """修改学生基本信息"""
        student_id = input("请输入学生ID: ").strip()
        student = self.find_student_by_id(student_id)

        if not student:
            print("未找到该学生")
            return

        print(f"\n修改学生: {student.name} (ID: {student_id})")
        print("（如果直接回车将保留原值）")

        try:
            new_name = input(f"姓名 ({student.name}): ").strip()
            student.name = new_name if new_name else student.name

            age_input = input(f"年龄 ({student.age}): ").strip()
            if age_input:
                student.age = int(age_input)

            new_sex = input(f"性别 ({student.sex}): ").strip()
            student.sex = new_sex if new_sex else student.sex

            new_grade = input(f"年级 ({student.grade}): ").strip()
            student.grade = new_grade if new_grade else student.grade

            self.save_students()
            print("修改成功!")
        except ValueError:
            print("错误：年龄必须是数字")

    def manage_scores(self):
        """成绩管理统一入口"""
        student_id = input("请输入学生ID: ").strip()
        student = self.find_student_by_id(student_id)

        if not student:
            print("未找到该学生")
            return

        print(f"\n--- 成绩管理: {student.name} ---")
        print("1. 添加成绩")
        print("2. 修改成绩")
        print("3. 删除成绩")
        print("4. 查看所有成绩")
        print("0. 返回上级菜单")

        try:
            choice = int(input("请选择 (0-4): "))

            if choice == 0:
                return
            elif choice == 4:
                student.show_scores()
                return

            subject = input("科目名称: ").strip()
            if not subject:
                print("科目名称不能为空")
                return

            if choice == 1:
                score = float(input("分数: "))
                student.add_score(subject, score)
                print(f"{subject}成绩已添加")
            elif choice == 2:
                if subject in student.scores:
                    new_score = float(input(f"新分数 (当前: {student.scores[subject]}): "))
                    student.modify_score(subject, new_score)
                    print(f"{subject}成绩已更新")
                else:
                    print("该科目无成绩记录")
            elif choice == 3:
                if subject in student.scores:
                    confirm = input(f"确定删除{subject}成绩? (y/n): ")
                    if confirm.lower() == 'y':
                        student.delete_score(subject)
                        print(f"{subject}成绩已删除")
                else:
                    print("该科目无成绩记录")

            self.save_students()
        except ValueError:
            print("错误：请输入有效的数字")
        except Exception as e:
            print(f"操作失败: {e}")

    def show_report_card(self):
        """显示成绩单（包含总分和平均分）"""
        search_type = input("按ID查询输入1，按姓名查询输入2: ").strip()

        if search_type == '1':
            student_id = input("请输入学生ID: ").strip()
            student = self.find_student_by_id(student_id)
        elif search_type == '2':
            name = input("请输入学生姓名: ").strip()
            students = self.find_student_by_name(name)
            if len(students) == 0:
                print("未找到该学生")
                return
            elif len(students) > 1:
                print(f"找到{len(students)}个同名学生:")
                for i, stu in enumerate(students, 1):
                    print(f"{i}. {stu.name} (ID: {stu.student_id})")
                try:
                    idx = int(input("请选择学生编号: ")) - 1
                    student = students[idx] if 0 <= idx < len(students) else None
                except:
                    print("选择无效")
                    return
            else:
                student = students[0]
        else:
            print("输入无效")
            return

        if not student:
            print("未找到该学生")
            return

        student.show_scores()
        input("\n按回车键继续...")

    def delete_student(self):
        """删除学生"""
        student_id = input("请输入要删除的学生ID: ").strip()
        student = self.find_student_by_id(student_id)

        if student:
            confirm = input(f"确定删除 {student.name}? (y/n): ").lower()
            if confirm == 'y':
                self.student_list = [s for s in self.student_list if s.student_id != student_id]
                self.save_students()
                print("删除成功")
            else:
                print("取消删除")
        else:
            print("未找到该学生")

    def search_student(self):
        """查询学生信息"""
        keyword = input("请输入学生姓名或ID: ").strip()
        results = []

        for student in self.student_list:
            if (keyword.lower() in student.name.lower() or
                    keyword == student.student_id):
                results.append(student)

        if not results:
            print("未找到匹配的学生")
            return

        print("\n--- 查询结果 ---")
        print(f"{'ID':<10}{'姓名':<8}{'年龄':<6}{'性别':<6}{'年级':<8}")
        print("-" * 50)
        for student in results:
            print(f"{student.student_id:<10}{student.name:<8}{student.age:<6}{student.sex:<6}{student.grade:<8}")
        input("\n按回车键继续...")

    def run(self):
        """系统主循环"""
        print("欢迎使用学生管理系统！")
        while True:
            choice = self.show_menu()

            if choice == 1:
                self.add_student()
            elif choice == 2:
                self.modify_student()
            elif choice == 3:
                self.delete_student()
            elif choice == 4:
                self.show_all_student()
            elif choice == 5:
                self.search_student()
            elif choice == 6:
                self.manage_scores()
            elif choice == 7:
                self.show_report_card()
            elif choice == 8:
                self.save_students()
            elif choice == 9:
                print("感谢使用学生管理系统，再见！")
                break


# 启动系统
if __name__ == "__main__":
    system = StudentManageSystem()
    system.run()