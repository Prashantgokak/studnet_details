def employe_details(name,emp_id,department,salary):
    result = (
        f"employee name : {name}\n"
        f"employee id : {emp_id}\n"
        f"department: {department}\n"
        f"salary : {salary}\n"
    )
    return result
if __name__ == "__main__":
    name = "prashant"
    emp_id = "E1001"
    department = "bca"
    salary  = 50000
    print(employe_details(name,emp_id,department,salary))