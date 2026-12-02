import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('instrumentos', '0002_instrumento_tiempo_limite'),
    ]

    operations = [
        migrations.AddField(
            model_name='instrumento',
            name='tipo_instrumento',
            field=models.CharField(
                choices=[
                    ('escala_likert', 'Escala Likert (escala global)'),
                    ('opciones_progresivas', 'Opciones progresivas (por ítem)'),
                ],
                default='escala_likert',
                help_text='Define cómo se presentan las opciones y se calcula el puntaje',
                max_length=30,
            ),
        ),
        migrations.CreateModel(
            name='ItemOpcion',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('modified_at', models.DateTimeField(auto_now=True)),
                ('texto', models.TextField()),
                ('valor', models.PositiveSmallIntegerField()),
                ('orden', models.PositiveIntegerField(default=0)),
                ('created_by', models.ForeignKey(editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='%(app_label)s_%(class)s_created', to=settings.AUTH_USER_MODEL)),
                ('item', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='opciones', to='instrumentos.item')),
                ('modified_by', models.ForeignKey(editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='%(app_label)s_%(class)s_modified', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['orden', 'valor'],
                'unique_together': {('item', 'valor')},
            },
        ),
        migrations.AlterField(
            model_name='respuesta',
            name='opcion',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='instrumentos.escalaopcion'),
        ),
        migrations.AddField(
            model_name='respuesta',
            name='item_opcion',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='respuestas', to='instrumentos.itemopcion'),
        ),
    ]
