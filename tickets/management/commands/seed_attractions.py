from decimal import Decimal

from django.core.management.base import BaseCommand

from tickets.models import Attraction

DATA = [
    ("Safári dos Leões", "leoes", "O rei da savana de pertinho.", "Observe a família de leões do mirante de vidro. A alimentação é às 15h, quando eles ficam mais ativos.", "25.00", None, 30),
    ("Mirante das Girafas", "girafas", "Dê folhas na mão para as girafas.", "Suba na plataforma e ofereça folhas às girafas, que chegam bem perto. Cestinha de folhas incluída.", "28.00", None, 25),
    ("Terra dos Elefantes", "elefantes", "O maior animal terrestre em ação.", "Acompanhe o banho dos elefantes e conheça a rotina de cuidados deles com os tratadores.", "30.00", None, 30),
    ("Pinguins do Gelo", "pinguins", "Um pedacinho da Antártida.", "Ambiente refrigerado com piscina de vidro: dá para ver os pinguins nadando por baixo. Leve um casaco leve.", "22.00", None, 20),
    ("Ilha dos Macacos", "macacos", "Acrobacias e muita bagunça.", "Trilha suspensa sobre a ilha onde saguis e macacos-prego brincam soltos. Guarde bem óculos e bonés.", "20.00", None, 25),
    ("Trilha dos Tigres", "tigres", "Listras de pertinho, em segurança.", "Passarela com túnel de vidro por onde os tigres passam sobre a sua cabeça.", "26.00", None, 25),
    ("Lago dos Hipopótamos", "hipopotamos", "Gigantes que vivem na água.", "Janela subaquática para ver os hipopótamos mergulhando e caminhando no fundo do lago.", "24.00", None, 20),
    ("Casa dos Répteis", "reptilario", "Cobras, jacarés e camaleões.", "Terrários com espécies brasileiras e de outros continentes. Conversa com o biólogo às 11h e às 16h.", "18.00", None, 25),
    ("Aviário Tropical", "aviario", "Entre tucanos e araras.", "Passeio dentro de um grande viveiro de aves soltas. Fale baixo para os tucanos se aproximarem.", "20.00", None, 30),
    ("Planície das Zebras", "zebras", "Listras para todo lado.", "Mirante na pradaria com zebras, antílopes e avestruzes dividindo o mesmo espaço.", "22.00", None, 20),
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
