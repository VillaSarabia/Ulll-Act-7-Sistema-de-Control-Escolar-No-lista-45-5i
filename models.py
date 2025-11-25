from django.db import models

class Alumno(models.Model):
    id_alumno = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    matricula = models.CharField(max_length=20)
    fecha_nacimiento = models.DateField()
    email = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Profesor(models.Model):
    id_profesor = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    email = models.CharField(max_length=100)
    salario = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre


class Materia(models.Model):
    id_materia = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    creditos = models.IntegerField()
    semestre = models.IntegerField()

    def __str__(self):
        return self.nombre


class Grupo(models.Model):
    id_grupo = models.AutoField(primary_key=True)
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE)
    aula = models.CharField(max_length=20)
    horario = models.CharField(max_length=50)

    def __str__(self):
        return f"Grupo {self.id_grupo} - {self.materia.nombre}"


class Inscripcion(models.Model):
    id_inscripcion = models.AutoField(primary_key=True)
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    grupo = models.ForeignKey(Grupo, on_delete=models.CASCADE)
    calificacion_final = models.DecimalField(max_digits=4, decimal_places=2)

    def __str__(self):
        return f"Inscripción {self.id_inscripcion}"
