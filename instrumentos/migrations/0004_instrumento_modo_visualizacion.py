from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('instrumentos', '0003_tipo_instrumento_item_opcion'),
    ]

    operations = [
        migrations.AddField(
            model_name='instrumento',
            name='modo_visualizacion',
            field=models.CharField(
                choices=[
                    ('paginado', 'Paginado (varias preguntas por página)'),
                    ('simulador', 'Simulador (una pregunta con navegación lateral)'),
                ],
                default='paginado',
                help_text='Define cómo se muestra el test al realizarlo. El paginado es el modo actual por defecto.',
                max_length=20,
            ),
        ),
    ]
