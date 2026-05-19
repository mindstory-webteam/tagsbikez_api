from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('categories', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='MotorcycleProduct',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200)),
                ('slug', models.SlugField(blank=True, max_length=220, unique=True)),
                ('short_description', models.TextField(blank=True)),
                ('featured_image', models.ImageField(upload_to='motorcycles/featured/')),
                ('banner_image', models.ImageField(upload_to='motorcycles/banners/')),
                ('engine_cc', models.CharField(blank=True, max_length=50)),
                ('power', models.CharField(blank=True, max_length=100)),
                ('torque', models.CharField(blank=True, max_length=100)),
                ('brochure_file', models.FileField(blank=True, null=True, upload_to='motorcycles/brochures/')),
                ('is_active', models.BooleanField(default=True)),
                ('display_order', models.PositiveIntegerField(default=0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('category', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='motorcycles', to='categories.productcategory')),
            ],
            options={
                'verbose_name': 'Motorcycle Product',
                'verbose_name_plural': 'Motorcycle Products',
                'ordering': ['display_order', 'name'],
            },
        ),
        migrations.CreateModel(
            name='ProductFeatureSection',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200)),
                ('description', models.TextField()),
                ('image', models.ImageField(upload_to='motorcycles/features/')),
                ('display_order', models.PositiveIntegerField(default=0)),
                ('motorcycle', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='features', to='motorcycles.motorcycleproduct')),
            ],
            options={
                'verbose_name': 'Product Feature Section',
                'verbose_name_plural': 'Product Feature Sections',
                'ordering': ['display_order'],
            },
        ),
    ]
