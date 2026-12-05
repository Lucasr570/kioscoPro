from django.db import migrations


class Migration(migrations.Migration):
    """
    Migración histórica que creaba el superusuario 'lucas' con credenciales
    en texto plano dentro del código.

    Se deja sin operaciones: la creación de usuarios ahora la realiza el
    comando `seed_demo`, leyendo credenciales desde variables de entorno.
    """

    dependencies = [
        ('api', '0004_remove_supplier_organizacion_and_more'),
    ]

    operations = []
