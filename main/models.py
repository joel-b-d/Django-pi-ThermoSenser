from django.db import models
from django.utils import timezone

class sensor_model(models.Model):     # used in views & serializer
    deg= models.FloatField()
    fah= models.FloatField()
    time= models.DateTimeField(default= timezone.now)

    class Meta:
        managed= True
        db_table="sensor_for_temp"   # used to create this table in the mysql



    # optional
    def condition(self):        # self - "cur dir table"
        if self.deg <= 0:       # too cold
            return 0
        elif self.deg <= 24:    # room temp
            return 1
        elif self.deg <= 100:   # boiling temp
            return 2
        elif self.deg <= 1000:  # very high temp
            return 3
        else:                   # ERROR
            return -1