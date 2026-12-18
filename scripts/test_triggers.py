from app.db import run_execute, run_select

print("TEST TRIGGER BEFORE INSERT (Abonamente)")
try:
    client_id = run_select("SELECT ID_client FROM Clienti LIMIT 1;")[0][0]
    user_id = run_select("SELECT ID_user FROM userC LIMIT 1;")[0][0]
    sesiune_id = run_select("SELECT ID_sesiune FROM Sesiuni LIMIT 1;")[0][0]
except IndexError:
    print("Error while reading data from the tables")
try:
    "INSERT INTO Abonamente (Pret, Durata, Activ, fk_idClientA, fk_idSesiuneA, fk_idUser) VALUES (%s, %s, %s, %s, %s, %s);",
    (100, "1 Luna", "DA", client_id, sesiune_id, user_id)
    print("OK: Valid insert")
except Exception as e:
    print("ERROR:", e)
print("Invalid insert")
try:
    run_execute(
        "INSERT INTO Abonamente (Pret, Durata, Activ, fk_idClientA, fk_idSesiuneA, fk_idUser) VALUES (%s, %s, %s, %s, %s, %s);",
        (100, "1 Luna", "Nj", client_id, sesiune_id, user_id)
    )
    print("ERROR: Invalid insert accepted, the trigger does NOT work")
except Exception as e:
    print("OK: Invalid insert REJECTED BY THE TRIGGER")
    print("DB message:", e)

print("\nTEST TRIGGER AFTER UPDATE (Review)")
id_antrenor = run_select("SELECT ID_antrenor, Scor_feedback FROM Antrenori LIMIT 1;")[0]
print(f"Current trainer score (ID {id_antrenor[0]}): {id_antrenor[1]}")
print("Adding a 5/5 review to update the trainer score")
run_execute(
    "INSERT INTO Review (Nota_antrenor, Comentariu, fk_idClientR, fk_idAntrenorR) VALUES (%s, %s, %s, %s);",
    (5, "Excelent!", client_id, id_antrenor[0])
)
nou_scor = run_select(f"SELECT Scor_feedback FROM Antrenori WHERE ID_antrenor = {id_antrenor[0]};")[0][0]
print(f"NEW trainer score after the trigger: {nou_scor}")

print("\nTRIGGER TEST FINISHED")