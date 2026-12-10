
from fastapi import FastAPI, Depends
from psycopg2.extras import RealDictCursor

from database import get_db

app = FastAPI()


# CREATE EMPLOYEE
@app.post("/employees")
def create_employee(
    name: str,
    email: str,
    department: str,
    conn=Depends(get_db)
):

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO employees (name, email, department)
        VALUES (%s, %s, %s)
        """,
        (name, email, department)
    )

    conn.commit()
    cursor.close()

    return {"message": "Employee created successfully"}



# UPDATE EMPLOYEE
@app.put("/employees/{id}")
def update_employee(
    id: int,
    name: str,
    email: str,
    department: str,
    conn=Depends(get_db)
):

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE employees
        SET name=%s, email=%s, department=%s
        WHERE id=%s
        """,
        (name, email, department, id)
    )

    conn.commit()

    updated = cursor.rowcount

    cursor.close()

    if updated == 0:
        return {"message": "Employee not found"}

    return {"message": "Employee updated successfully"}


# DELETE EMPLOYEE
@app.delete("/employees/{id}")
def delete_employee(id: int, conn=Depends(get_db)):

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE id=%s",
        (id,)
    )

    conn.commit()

    deleted = cursor.rowcount

    cursor.close()

    if deleted == 0:
        return {"message": "Employee not found"}

    return {"message": "Employee deleted successfully"}
