import os
import random
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from api.models import Client, Expense, Product, Sale, SaleItem, Supplier

User = get_user_model()


# (nombre, dirección, teléfono, email)
PROVEEDORES = [
    ('Distribuidora Norte', 'Av. Rivadavia 1234', '11-4555-1001', 'ventas@distnorte.com.ar'),
    ('Lácteos del Sur', 'Ruta 3 Km 45', '11-4555-1002', 'pedidos@lacteosdelsur.com.ar'),
    ('Bebidas Express', 'Calle 9 de Julio 567', '11-4555-1003', 'contacto@bebidasexpress.com.ar'),
    ('Tabacalera Central', 'Av. Corrientes 890', '11-4555-1004', 'mayorista@tabacaleracentral.com.ar'),
    ('Golosinas Argentinas', 'Pasaje del Sol 210', '11-4555-1005', 'info@golosinasarg.com.ar'),
]

# (nombre, categoría, precio, costo, stock, stock mínimo, índice proveedor)
PRODUCTOS = [
    ('Alfajor Triple Chocolate', 'kiosco', 1200, 800, 80, 10, 0),
    ('Alfajor de Dulce de Leche', 'kiosco', 1100, 750, 90, 10, 0),
    ('Chicles Menta', 'kiosco', 350, 200, 150, 20, 4),
    ('Chocolate con Leche', 'kiosco', 1500, 1000, 60, 10, 0),
    ('Papas Fritas Clásicas', 'kiosco', 1800, 1200, 70, 12, 4),
    ('Maní Salado', 'kiosco', 900, 600, 50, 10, 4),
    ('Caramelos Surtidos', 'kiosco', 300, 150, 200, 30, 4),
    ('Galletitas de Agua', 'kiosco', 800, 500, 100, 15, 4),
    ('Galletitas de Chocolate', 'kiosco', 950, 620, 100, 15, 4),
    ('Barrita de Cereal', 'kiosco', 700, 450, 120, 15, 0),
    ('Arroz Largo Fino 1kg', 'despensa', 1600, 1100, 40, 8, 0),
    ('Fideos Spaghetti 500g', 'despensa', 1200, 800, 60, 10, 0),
    ('Aceite de Girasol 1L', 'despensa', 2800, 2100, 30, 6, 0),
    ('Azúcar 1kg', 'despensa', 1400, 1000, 45, 8, 0),
    ('Yerba Mate 1kg', 'despensa', 4500, 3500, 35, 6, 0),
    ('Café Molido 250g', 'despensa', 3200, 2400, 25, 5, 0),
    ('Leche Entera 1L', 'despensa', 1300, 950, 50, 10, 1),
    ('Queso Cremoso 200g', 'despensa', 2500, 1800, 20, 5, 1),
    ('Marlboro Box', 'cigarrillos', 3200, 2600, 60, 10, 3),
    ('Lucky Strike Box', 'cigarrillos', 3000, 2400, 55, 10, 3),
    ('Camel Box', 'cigarrillos', 3100, 2500, 40, 8, 3),
    ('Philip Morris Box', 'cigarrillos', 2900, 2300, 45, 8, 3),
    ('Coca-Cola 500ml', 'bebidas', 1500, 1000, 100, 20, 2),
    ('Pepsi 500ml', 'bebidas', 1400, 950, 80, 15, 2),
    ('Agua Mineral 500ml', 'bebidas', 800, 450, 120, 20, 2),
    ('Jugo de Naranja 1L', 'bebidas', 1800, 1300, 50, 10, 2),
    ('Energizante 473ml', 'bebidas', 2200, 1600, 60, 10, 2),
    ('Cerveza Rubia 473ml', 'bebidas', 1900, 1400, 70, 12, 2),
    ('Gaseosa Lima Limón 500ml', 'bebidas', 1400, 950, 70, 12, 2),
]

# (nombre, dirección, teléfono)
CLIENTES = [
    ('Juan Pérez', 'Av. Siempre Viva 742', '11-6001-0001'),
    ('María González', 'Belgrano 245', '11-6001-0002'),
    ('Carlos Rodríguez', 'San Martín 1020', '11-6001-0003'),
    ('Lucía Fernández', 'Mitre 88', '11-6001-0004'),
    ('Martín López', 'Sarmiento 455', '11-6001-0005'),
    ('Sofía Martínez', 'Rivadavia 3100', '11-6001-0006'),
    ('Diego Sánchez', 'Alsina 670', '11-6001-0007'),
    ('Valeria Romero', 'Moreno 1290', '11-6001-0008'),
    ('Nicolás Torres', '9 de Julio 540', '11-6001-0009'),
    ('Gabriela Díaz', 'Urquiza 175', '11-6001-0010'),
]

# (categoría, descripción, monto)
EGRESOS = [
    ('Servicios', 'Factura de luz', 18000),
    ('Servicios', 'Internet', 12000),
    ('Servicios', 'Gas', 7000),
    ('Impuestos', 'Ingresos Brutos', 9500),
    ('Impuestos', 'Tasa municipal', 6000),
    ('Alquiler', 'Alquiler del local', 85000),
    ('Sueldos', 'Sueldo empleado', 120000),
    ('Sueldos', 'Aguinaldo', 60000),
    ('Proveedores', 'Reposición de mercadería', 65000),
    ('Proveedores', 'Compra de bebidas', 40000),
    ('Varios', 'Artículos de limpieza', 4500),
    ('Varios', 'Insumos de librería', 8000),
]


class Command(BaseCommand):
    help = (
        'Crea/actualiza el usuario demo y siembra datos de ejemplo. '
        'Es idempotente: si los datos ya existen, no los duplica.'
    )

    def add_arguments(self, parser):
        parser.add_argument(
            '--reset',
            action='store_true',
            help='Elimina los datos del usuario demo antes de volver a sembrar.',
        )

    @transaction.atomic
    def handle(self, *args, **options):
        demo_username = os.environ.get('DEMO_USERNAME', 'demo')
        demo_password = os.environ.get('DEMO_PASSWORD', 'Demo2026!')
        demo_email = os.environ.get('DEMO_EMAIL', 'demo@kioscopro.local')

        demo_user = self._crear_usuario_demo(demo_username, demo_password, demo_email)
        self._crear_superusuario()

        if options['reset']:
            self._limpiar_datos(demo_user)
            self.stdout.write(self.style.WARNING('Datos demo anteriores eliminados.'))

        if Product.objects.filter(user=demo_user).exists():
            self.stdout.write(
                self.style.SUCCESS(
                    f'Los datos demo de "{demo_username}" ya existen; se omite el sembrado.'
                )
            )
            return

        suppliers = self._crear_proveedores(demo_user)
        products = self._crear_productos(demo_user, suppliers)
        clients = self._crear_clientes(demo_user)
        self._crear_egresos(demo_user)
        self._crear_ventas(demo_user, products, clients)

        self.stdout.write(
            self.style.SUCCESS(
                'Datos demo creados: '
                f'{len(products)} productos, {len(clients)} clientes, '
                f'{len(suppliers)} proveedores, {len(EGRESOS)} egresos y 24 ventas.'
            )
        )
        self.stdout.write(
            self.style.SUCCESS(
                f'Usuario demo: {demo_username} (la contraseña se toma de DEMO_PASSWORD).'
            )
        )

    def _crear_usuario_demo(self, username, password, email):
        user, created = User.objects.get_or_create(
            username=username,
            defaults={'email': email},
        )
        user.email = email
        user.is_active = True
        # Django hashea la contraseña automáticamente con PBKDF2.
        user.set_password(password)
        user.save()

        if created:
            self.stdout.write(self.style.SUCCESS(f'Usuario demo "{username}" creado.'))
        else:
            self.stdout.write(f'Usuario demo "{username}" actualizado.')
        return user

    def _crear_superusuario(self):
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME')
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')
        email = os.environ.get('DJANGO_SUPERUSER_EMAIL', '')

        if not username or not password:
            self.stdout.write(
                'DJANGO_SUPERUSER_USERNAME/PASSWORD no definidos; se omite el superusuario.'
            )
            return

        admin, created = User.objects.get_or_create(
            username=username,
            defaults={'email': email},
        )
        admin.email = email or admin.email
        admin.is_staff = True
        admin.is_superuser = True
        admin.is_active = True
        admin.set_password(password)
        admin.save()

        estado = 'creado' if created else 'actualizado'
        self.stdout.write(self.style.SUCCESS(f'Superusuario "{username}" {estado}.'))

    def _limpiar_datos(self, user):
        Sale.objects.filter(user=user).delete()
        Expense.objects.filter(user=user).delete()
        Product.objects.filter(user=user).delete()
        Client.objects.filter(user=user).delete()
        Supplier.objects.filter(user=user).delete()

    def _crear_proveedores(self, user):
        return [
            Supplier.objects.create(user=user, name=name, address=address, phone=phone, email=email)
            for name, address, phone, email in PROVEEDORES
        ]

    def _crear_productos(self, user, suppliers):
        products = []
        for index, (name, category, price, cost, stock, min_stock, supplier_index) in enumerate(
            PRODUCTOS, start=1
        ):
            products.append(
                Product.objects.create(
                    user=user,
                    barcode=f'7790000{index:06d}',
                    name=name,
                    category=category,
                    price=Decimal(price),
                    cost=Decimal(cost),
                    stock=stock,
                    minStock=min_stock,
                    supplier=suppliers[supplier_index],
                )
            )
        return products

    def _crear_clientes(self, user):
        return [
            Client.objects.create(
                user=user,
                name=name,
                address=address,
                phone=phone,
                debt=Decimal('0.00'),
            )
            for name, address, phone in CLIENTES
        ]

    def _crear_egresos(self, user):
        now = timezone.now()
        for category, description, amount in EGRESOS:
            expense = Expense.objects.create(
                user=user,
                category=category,
                description=description,
                amount=Decimal(amount),
            )
            fecha = now - timedelta(
                days=random.randint(0, 29),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59),
            )
            Expense.objects.filter(pk=expense.pk).update(date=fecha)

    def _crear_ventas(self, user, products, clients):
        random.seed(42)
        now = timezone.now()
        metodos = ['efectivo'] * 6 + ['transferencia'] * 3 + ['cuenta'] * 1

        for _ in range(24):
            disponibles = [product for product in products if product.stock > 0]
            if not disponibles:
                break

            seleccionados = random.sample(disponibles, k=min(random.randint(1, 4), len(disponibles)))
            items = []
            total = Decimal('0')

            for product in seleccionados:
                cantidad = random.randint(1, min(3, product.stock))
                if cantidad <= 0:
                    continue
                items.append((product, cantidad))
                total += product.price * cantidad

            if not items:
                continue

            metodo = random.choice(metodos)
            client = random.choice(clients) if metodo == 'cuenta' else None

            sale = Sale.objects.create(
                user=user,
                total=total,
                paymentMethod=metodo,
                client=client,
            )

            for product, cantidad in items:
                SaleItem.objects.create(
                    sale=sale,
                    product=product,
                    quantity=cantidad,
                    price_at_sale=product.price,
                )
                product.stock -= cantidad
                product.save(update_fields=['stock'])

            if metodo == 'cuenta' and client:
                client.debt += total
                client.save(update_fields=['debt'])

            # Sale.date es auto_now_add: se ajusta después para repartir las
            # ventas en los últimos 30 días y que los reportes tengan datos.
            fecha = now - timedelta(
                days=random.randint(0, 29),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59),
            )
            Sale.objects.filter(pk=sale.pk).update(date=fecha)
