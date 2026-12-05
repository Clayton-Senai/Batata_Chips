from decimal import Decimal

from django.core.management.base import BaseCommand

from tickets.models import Attraction

DATA = [
    ("Montanha-Russa Trovão", "montanha-russa", "Curvas fechadas e queda de 30 metros.", "O clássico do parque: sobe devagar, despenca de repente e passa por três loopings. Segure firme e grite à vontade.", "40.00", 120, 3),
    ("Roda-Gigante Mirante", "roda-gigante", "A vista mais alta da cidade.", "Cabines fechadas, 45 metros de altura e uma volta tranquila para ver o parque inteiro. Ótima ao pôr do sol.", "35.00", None, 12),
    ("Carrossel Encantado", "carrossel", "Cavalinhos e música para toda a família.", "Cavalinhos coloridos, luzes e música de realejo. Crianças pequenas entram acompanhadas de um adulto.", "20.00", None, 4),
    ("Barco Viking", "barco-viking", "Balanço gigante de ponta a ponta.", "O barco vai e volta cada vez mais alto até quase ficar de ponta-cabeça. Frio na barriga garantido.", "30.00", 110, 4),
    ("Torre Queda Livre", "torre-livre", "Sobe 50 metros e despenca.", "Você é içado até o topo, fica alguns segundos olhando o horizonte e então a queda começa.", "38.00", 130, 2),
    ("Bate-Bate", "bate-bate", "Batidas, risadas e nenhuma pressa.", "Carrinhos elétricos numa pista cercada. Vale tudo, menos sair da pista.", "22.00", 100, 5),
    ("Trem Fantasma", "trem-fantasma", "Um passeio no escuro cheio de sustos.", "Entre no vagão e atravesse a mansão assombrada. Não recomendado para quem se assusta fácil.", "28.00", 100, 6),
    ("Rio Bravo (Rafting)", "rafting", "Bote circular em corredeiras.", "Barcos para até 6 pessoas descem um rio com ondas e cachoeiras. Leve roupa para se molhar.", "42.00", 120, 7),
    ("Cadeiras Voadoras", "cadeiras-voadoras", "Gire no ar presa a uma cadeira.", "Cadeiras presas a correntes voam em círculos enquanto a torre sobe e gira. Dá para ver tudo lá de cima.", "26.00", 110, 3),
    ("Tirolesa Gavião", "tirolesa", "Voe sobre as copas das árvores.", "200 metros de cabo sobre o lago, com equipamento completo e instrutor na plataforma.", "45.00", 120, 2),
]


class Command(BaseCommand):
    help = "Cria/atualiza as 10 atrações iniciais."

    def handle(self, *args, **opts):
        for i, (name, slug, tag, desc, price, h, dur) in enumerate(DATA, start=1):
            Attraction.objects.update_or_create(slug=slug, defaults={
                "name": name, "tagline": tag, "description": desc,
                "price": Decimal(price), "min_height_cm": h,
                "duration_min": dur, "position": i, "active": True,
            })
        self.stdout.write(self.style.SUCCESS(f"{len(DATA)} atrações prontas."))
