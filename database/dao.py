from database.DB_connect import DBConnect
from model.airport import Airport
from model.volo import Volo

class DAO:
    def __init__(self):
        pass

    @staticmethod
    def get_all_airports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_voli():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT ORIGIN_AIRPORT_ID, DESTINATION_AIRPORT_ID, count(*) as n_voli from flights f group by ORIGIN_AIRPORT_ID, DESTINATION_AIRPORT_ID order by ORIGIN_AIRPORT_ID asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Volo(**row))

        cursor.close()
        conn.close()
        return result
