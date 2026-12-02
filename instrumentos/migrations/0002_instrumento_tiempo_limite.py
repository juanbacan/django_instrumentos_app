from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('instrumentos', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='instrumento',
            name='tiempo_limite_activo',
            field=models.BooleanField(
                default=False,
                help_text='Si está activo, el test tendrá un tiempo máximo para completarse',
            ),
        ),
        migrations.AddField(
            model_name='instrumento',
            name='tiempo_limite_minutos',
            field=models.PositiveIntegerField(
                blank=True,
                help_text='Duración máxima del test en minutos (requerido si el límite de tiempo está activo)',
                null=True,
            ),
        ),
    ]
