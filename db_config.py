import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "3PyMmPb5BkG9jJj.root",
        password = "5SfB4zwNeN6zCEf8",
        database = "student_task_manager",
        port = 4000
    )

    return connection