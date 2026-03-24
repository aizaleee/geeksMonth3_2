import flet as ft
from db import main_db
from datetime import  datetime


def main(page: ft.Page):
    page.title = 'ToDoList'
    page.theme_mode = ft.ThemeMode.DARK

    task_list = ft.Column(spacing=10)

    filter_type = 'all' 


    def load_task():
        task_list.controls.clear()
        for task_id, task, completed, date in main_db.get_tasks(filter_type=filter_type):
            task_list.controls.append(view_tasks(task_id=task_id, task_text=task, completed=completed, date=date))
            page.update()



    def view_tasks(task_id, task_text, completed=None, date=None):
        task_field = ft.TextField(value=task_text, read_only=True, expand=True)

        date_field = ft.TextField(value=date, read_only=True)


        checkbox_task = ft.Checkbox(value=bool(completed), on_change=lambda e:toogle_task(task_id=task_id, is_completed=e.control.value))
    
        # def current_time():
            # for task_id, task, completed, date in main_db.get_date(date=date):
            #     task.task_list.controls.append(view_tasks(task_id=task_id, task_text=task, completed=completed, date=date))
            #     page.update()

        # def save_date(_):
        #     date_value = date_field.value

        # date_field = ft.

        date = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
        # time_text = ft.Text(date, size=10)

        def enable_edit(_):
            if task_field.read_only == True:
                task_field.read_only = False
            else:
                task_field.read_only = True 
            page.update()

        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=enable_edit)

        def save_task(_):
            main_db.update_task(task_id=task_id, new_task=task_field.value)
            task_field.read_only=True
            page.update()

        save_button=ft.IconButton(icon=ft.Icons.SAVE, on_click=save_task)

        def delete_selected(_):
            main_db.delete_task(task_id=task_id)
            print('deleted successfully')
            load_task()
            page.update()


        delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete_selected)

        

        return ft.Row([checkbox_task, task_field, date_field ,edit_button, save_button, delete_button])
    
    def toogle_task(task_id, is_completed):
        main_db.update_task(task_id=task_id, completed=int(is_completed) )
        
        page.update()


    def add_task_db(_):
        if task_input.value:
            task = task_input.value
            date = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
            task_id = main_db.add_task(task=task, date=date)
            print(f'the action {task} been added to db {task_id}')

            task_list.controls.append(view_tasks(task_id=task_id, task_text=task, date=date))

            task_input.value = None
            page.update()
            load_task()

    task_input = ft.TextField(label='enter the action', expand=True, on_submit=add_task_db)
    send_button = ft.Button('SEND', on_click=add_task_db)

    main_objects = ft.Row([task_input, send_button])
     
    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        print(filter_type)
        load_task()


    filter_buttons = ft.Row([
        ft.Button('all tasks', on_click=lambda e: set_filter('all')),
        ft.Button('in progress', on_click=lambda e: set_filter('uncompleted')),
        ft.Button('done', on_click=lambda e: set_filter('completed')),
    ], alignment= ft.MainAxisAlignment.SPACE_EVENLY)

    


    page.add(main_objects,filter_buttons, task_list)
    load_task()

if __name__ == '__main__':
    main_db.init_2_db()
    ft.run(main)

