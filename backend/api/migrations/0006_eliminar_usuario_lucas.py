from django.db import migrations


def eliminar_usuario_lucas(apps, schema_editor):
    """Elimina el superusuario legado 'lucas' creado por la migración 0005."""
    User = apps.get_model('auth', 'User')

    # La tabla api_subscription es legada (el sistema de suscripciones ya no
    # existe en el código) y no forma parte del estado de migraciones. Si
    # quedaron filas apuntando a lucas, hay que borrarlas antes del usuario.
    tables = schema_editor.connection.introspection.table_names()
    if 'api_subscription' in tables:
        with schema_editor.connection.cursor() as cursor:
            cursor.execute(
                'DELETE FROM api_subscription WHERE user_id IN '
                '(SELECT id FROM auth_user WHERE username = %s)',
                ['lucas'],
            )

    User.objects.filter(username='lucas').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0005_crear_superusuario_inicial'),
    ]

    operations = [
        migrations.RunPython(eliminar_usuario_lucas, migrations.RunPython.noop),
    ]
