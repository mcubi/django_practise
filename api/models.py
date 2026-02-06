from django.db import models


class ErrorReport(models.Model): 
    code = models.IntegerField() #error code
    description = models.TextField() #short desc
    date = models.DateTimeField() #date

    def __str__(self):
        return f"Error {self.code}" #return the code