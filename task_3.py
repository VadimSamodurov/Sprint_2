class PointsForPlace:
    def __init__(self):
        self.points = 0

    def get_points_for_place(self, place):
        self.points = 0
        if place > 100:
            print('Баллы начисляются только первым 100 участникам')
        elif place < 1:
            print('Спортсмен не может занять нулевое или отрицательное место')
        else:
            self.points = 101 - place
        return self.points


class PointsForMeters:
    def __init__(self):
        self.points = 0

    def get_points_for_meters(self, meters):
        self.points = 0
        if meters < 0:
            print('Количество метров не может быть отрицательным')
        else:
            self.points = meters * 0.5
        return self.points


class TotalPoints(PointsForPlace, PointsForMeters):
    def get_total_points(self, meters, place):
        total = self.get_points_for_place(place) + self.get_points_for_meters(meters)
        return total