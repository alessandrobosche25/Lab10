from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    @staticmethod
    def get_filiali():
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM filiale """
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Filiale(
                    id=row["id"],
                    codice=row["codice"],
                    nome=row["nome"],
                    citta=row["citta"],
                    provincia=row["provincia"],
                    latitudine=row["latitudine"],
                    longitudine=row["longitudine"]
                ))
        except Exception as e:
            print(f"Errore durante la query get_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_collegamenti():
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_1,
                           GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_2,
                           SUM(importo) AS importo_totale,
                           COUNT(*) AS numero_bonifici
                    FROM bonifico
                    WHERE id_filiale_origine <> id_filiale_destinazione
                    GROUP BY id_filiale_1, id_filiale_2 """
        try:
            cursor.execute(query)
            for row in cursor:
                result.append({
                    "id_filiale_1": row["id_filiale_1"],
                    "id_filiale_2": row["id_filiale_2"],
                    "importo_totale": float(row["importo_totale"]),
                    "numero_bonifici": row["numero_bonifici"]
                })
        except Exception as e:
            print(f"Errore durante la query get_collegamenti: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result