import os
import django

# Configurar o Django para rodar fora do servidor
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'setup.settings')
django.setup()

from workouts.models import Exercise

# ---------------------------
#  EXERCÍCIOS + GIFS ESTÁVEIS
# ---------------------------
exercises_data = [
    # --- PEITO ---
    {
        "name": "Flexão de Braço (Push-up)",
        "muscle_group": "chest",
        "difficulty": "beg",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2018/09/pushup.gif",
    },
    {
        "name": "Supino Reto (Bench Press)",
        "muscle_group": "chest",
        "difficulty": "beg",
        "image_url": "https://i.pinimg.com/originals/f2/3b/e9/f23be9a08d0cfa3b40edaaad079dff93.gif",
    },
    {
        "name": "Crossover (Polia)",
        "muscle_group": "chest",
        "difficulty": "adv",
        "image_url": "https://i0.wp.com/meutreinador.com/wp-content/uploads/2024/04/Crossover-polia-alta.gif?fit=1080%2C1080&ssl=1",
    },
    {
        "name": "Voador / Peck Deck",
        "muscle_group": "chest",
        "difficulty": "beg",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/voador-no-aparelho.gif",
    },
    {
        "name": "Supino Reto com Halteres",
        "muscle_group": "chest",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2020/06/dumbbell-bench-press.gif",
    },  
    {
        "name": "Supino Inclinado com Halteres",
        "muscle_group": "chest",
        "difficulty": "int",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/supino-inclinado-com-halteres.gif",
    },
    {
        "name": "Crucifixo Reto com Halteres",
        "muscle_group": "chest",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2023/09/dumbbell-fly.gif",
    },
    {
        "name": "Crossover Alto → Baixo (parte inferior)",
        "muscle_group": "chest",
        "difficulty": "int",
        "image_url": "https://i0.wp.com/meutreinador.com/wp-content/uploads/2024/12/CrossOver-na-Polia-Baixa.gif?resize=360%2C360&ssl=1",
    },
    {
        "name": "Flexão Declive",
        "muscle_group": "chest",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2019/12/decline-pushup.gif",
    },
    {
        "name": "Supino Reto com Barra",
        "muscle_group": "chest",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2017/09/barbell-bench-press.gif",
    },
    {
        "name": "Supino Inclinado com Barra",
        "muscle_group": "chest",
        "difficulty": "adv",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/supino-inclinado-com-barra.gif"
    },
    {
        "name": "Supino Declinado com Barra",
        "muscle_group": "chest",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2018/09/barbell-decline-bench-press.gif",
    },
    {
        "name": "Flexão Explosiva (Plyo Push-Up)",
        "muscle_group": "chest",
        "difficulty": "adv",
        "image_url": "https://fitnessprogramer.com/wp-content/uploads/2021/06/Clap-Push-Up.gif",
    },
          
    # --- COSTAS ---
    {
        "name": "Puxada Frontal",
        "muscle_group": "back",
        "difficulty": "beg",
        "image_url": "https://media.tenor.com/PVR9ra9tAwcAAAAM/pulley-pegada-aberta.gif",
    },
    {
        "name": "Remada Curvada",
        "muscle_group": "back",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/06/barbell-pendlay-row.gif",
    },
    {
        "name": "Remada Sentad",
        "muscle_group": "back",
        "difficulty": "beg",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2021/09/remada-sentado-com-cabos-e-triangulo-para-costas.gif",
    },
    {
        "name": "Remada Alta na Máquina",
        "muscle_group": "back",
        "difficulty": "beg",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/ombros-remada-alta-no-cabo.gif",
    },
    {
        "name": "Remada Unilateral na Máquina",
        "muscle_group": "back",
        "difficulty": "beg",
        "image_url": "https://media.tenor.com/ZA7d-cdoYEIAAAAM/bentoverrows.gif",
    },
    {
        "name": "Puxada Triângulo ",
        "muscle_group": "back",
        "difficulty": "beg",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/costas-puxada-para-frente-no-pulley-com-triangulo.gif",
    },
    {
        "name": "Remada Curvada com Halteres ",
        "muscle_group": "back",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2023/11/dumbbell-bent-over-row.gif",
    },
    {
        "name": "Remada Unilateral com Halter ",
        "muscle_group": "back",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2023/11/dumbbell-one-arm-bentover-row.gif",
    },
    {
        "name": "Barra Fixa com Elástico",
        "muscle_group": "back",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2019/04/chinup.gif",
    },
    {
        "name": "Pulldown Pegada Fechada",
        "muscle_group": "back",
        "difficulty": "int",
        "image_url": "https://fitnessvolt.com/wp-content/uploads/2023/09/close-grip-lat-pulldown.gif",
    },
    {
        "name": "Pullover no Cabo",
        "muscle_group": "back",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/09/pulldown-corda.gif",
    },
    {
        "name": "Barra Fixa",
        "muscle_group": "back",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/05/weighted-pullup.gif",
    },
    {
        "name": "Remada Curvada com Barra (Bent-Over Barbell Row)",
        "muscle_group": "back",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/06/barbell-reverse-grip-bent-over-row.gif",
    },
    {
        "name": "Levantamento Terra (Deadlift)",
        "muscle_group": "back",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2017/11/barbell-deadlift.gif",
    },
    {
        "name": "Barra Fixa com Peso",
        "muscle_group": "back",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2023/10/assisted-pullup.gif",
    },
    {
        "name": "Remada Cavalinho (T-Bar Row)",
        "muscle_group": "back",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2025/03/remada-cavalinho.gif",
    }, 

    # --- PERNAS ---
    {
        "name": "Agachamento Livre (Squat)",
        "muscle_group": "legs",
        "difficulty": "beg",
        "image_url": "https://media.tenor.com/Re3T3B66V9UAAAAM/barbellsquats-gymexercisesmen.gif",
    },
    {
        "name": "Leg Press",
        "muscle_group": "legs",
        "difficulty": "beg",
        "image_url": "https://media.tenor.com/e0qeS17dv7QAAAAM/legpress45-leg-press.gif",
    },
    {
        "name": "Afundo ",
        "muscle_group": "legs",
        "difficulty": "beg",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/agachamento-afundo-no-step.gif",
    },
    {
        "name": "Agachamento Livre",
        "muscle_group": "legs",
        "difficulty": "beg",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2019/01/barbell-low-bar-squat.gif",
    },
    {
        "name": "Leg Press",
        "muscle_group": "legs",
        "difficulty": "beg",
        "image_url": "https://media.tenor.com/e0qeS17dv7QAAAAM/legpress45-leg-press.gif",
    },
    {
        "name": "Cadeira Extensora",
        "muscle_group": "legs",
        "difficulty": "beg",
        "image_url": "https://media.tenor.com/fNeMiJuGmEcAAAAM/cadeira-extensora-extensora.gif",
    },
    {
        "name": "Mesa Flexora",
        "muscle_group": "legs",
        "difficulty": "beg",
        "image_url": "https://media.tenor.com/fj_cZPprAyMAAAAM/gym.gif",
    },
    {
        "name": "Agachamento Búlgaro",
        "muscle_group": "legs",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/06/agachamento-bulgaro.gif",
    },
    {
        "name": "Agachamento com Halteres",
        "muscle_group": "legs",
        "difficulty": "int",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2021/09/agachamento-com-halteres.gif",
    },
    {
        "name": "Stiff com Halteres",
        "muscle_group": "legs",
        "difficulty": "int",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2021/09/levantamento-terra-deadlift-stiff-com-halteres-1.gif",
    },
    {
        "name": "Agachamento Sumô ",
        "muscle_group": "legs",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/02/agachamento-sumo.gif",
    },
   
    {
        "name": "Stiff com Barra",
        "muscle_group": "legs",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2017/11/smith-full-squat.gif",
    },
    {
        "name": "Agachamento Frontal",
        "muscle_group": "legs",
        "difficulty": "adv",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/11/agachamento-frontal-com-barra.gif",
    },
    {
        "name": "Levantamento Terra ",
        "muscle_group": "legs",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2017/11/barbell-deadlift.gif",
    },
    {
        "name": "Avanço com Barra",
        "muscle_group": "legs",
        "difficulty": "adv",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/agachamento-afundo-com-barra.gif",
    },

    # --- OMBROS ---
    {
        "name": "Desenvolvimento com Halteres",
        "muscle_group": "shoulders",
        "difficulty": "beg",
        "image_url": "https://media.tenor.com/wTulE6li6AEAAAAM/afundo-com-halteres.gif",
    },
    {
        "name": "Elevação Lateral",
        "muscle_group": "shoulders",
        "difficulty": "adv",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/ombros-elevacao-lateral-de-ombros-com-halteres.gif",
    },
    {
        "name": "Desenvolvimento Militar",
        "muscle_group": "shoulders",
        "difficulty": "int",
        "image_url": "https://media.tenor.com/vFJSvh8AvhAAAAAM/a1.gif"
    },
    {
        "name": "Elevação Frontal",
        "muscle_group": "shoulders",
        "difficulty": "beg",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2018/09/elevacao-frontal-com-anilha-v2.gif"
    },
    {
        "name": "Elevação Lateral no Cabo",
        "muscle_group": "shoulders",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2023/12/cable-one-arm-lateral-raise.gif"
    },
    {
        "name": "Remada Alta",
        "muscle_group": "shoulders",
        "difficulty": "int",
        "image_url": "https://static.wixstatic.com/media/2edbed_4d703635f5b84daf95d094ba48521489~mv2.gif"
    },
    {
        "name": "Arnold Press",
        "muscle_group": "shoulders",
        "difficulty": "adv",
        "image_url": "https://fitnessprogramer.com/wp-content/uploads/2021/10/Half-Arnold-Press.gif"
    },
    {
        "name": "Crucifixo Inverso ",
        "muscle_group": "shoulders",
        "difficulty": "beg",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2018/03/lever-seated-reverse-fly-parallel-grip.gif"
    },
    {
        "name": "Desenvolvimento com Barra",
        "muscle_group": "shoulders",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/03/desenvolvimento-com-barra-sentado.gif"
    },
    {
        "name": "Elevação Diagonal",
        "muscle_group": "shoulders",
        "difficulty": "beg",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2018/03/elevacao-em-y-com-halteres-banco-inclinado.gif"
    },
    {
        "name": "Face Pull",
        "muscle_group": "shoulders",
        "difficulty": "int",
        "image_url": "https://burnfit.io/wp-content/uploads/2023/11/FACE_PULL.gif"
    },
    {
        "name": "Rotação Externa com Cabo",
        "muscle_group": "shoulders",
        "difficulty": "beg",
        "image_url": "https://treinototal.com.br/wp-content/uploads/2023/11/manguito-rotador.gif"
    },
    {
        "name": "Desenvolvimento no Smith",
        "muscle_group": "shoulders",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/01/smith-seated-shoulder-press.gif"
    },
    {
        "name": "Elevação Lateral Inclinada",
        "muscle_group": "shoulders",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2023/05/elevacao-lateral-inclinada-1.gif"
    },
    {
        "name": "Remada Alta com Halteres",
        "muscle_group": "shoulders",
        "difficulty": "int",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/ombros-remada-alta-em-pe-com-halteres.gif"
    },
    # --- BRAÇOS ---
    {
        "name": "Rosca Direta (Bíceps)",
        "muscle_group": "arms",
        "difficulty": "beg",
        "image_url": "https://i.pinimg.com/originals/67/b9/7a/67b97ad79f373c490263d1dea8c31e38.gif",
    },
    {
        "name": "Tríceps Corda",
        "muscle_group": "arms",
        "difficulty": "beg",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2021/07/triceps-no-pulley-atras-ca-cabeca.gif",
    },
    {
        "name": "Rosca Martelo",
        "muscle_group": "arms",
        "difficulty": "beg",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2023/04/dumbbell-hammer-curl-v-2.gif"
    },
    {
        "name": "Rosca Alternada",
        "muscle_group": "arms",
        "difficulty": "beg",
        "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRM4yrc8jojfxd61aYFXdlc8AzhZ1YPLMv8Ow&s"
    },
    {
        "name": "Rosca Scott",
        "muscle_group": "arms",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/10/lever-hammer-grip-preacher-curl.gif"
    },
    {
        "name": "Rosca Concentrada",
        "muscle_group": "arms",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2023/05/cable-seated-one-arm-concentration-curl.gif"
    },
    {
        "name": "Rosca Inversa",
        "muscle_group": "arms",
        "difficulty": "adv",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/03/barbell-reverse-curl.gif"
    },
    {
        "name": "Tríceps Testa",
        "muscle_group": "arms",
        "difficulty": "int",
        "image_url": "https://media.tenor.com/ToAHkKHVQP4AAAAM/on-lying-triceps-al%C4%B1n-press.gif"
    },
    {
        "name": "Tríceps Banco",
        "muscle_group": "arms",
        "difficulty": "beg",
        "image_url": "https://karoldeliberato.com.br/wp-content/uploads/2023/05/image109.gif"
    },
    {
        "name": "Tríceps Francês com Halter",
        "muscle_group": "arms",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2025/01/triceps-frances-com-um-halter-sentado.gif"
    },
    {
        "name": "Mergulho nas Paralelas",
        "muscle_group": "arms",
        "difficulty": "adv",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2020/12/paralelas.gif"
    },
    {
        "name": "Kickback de Tríceps",
        "muscle_group": "arms",
        "difficulty": "beg",
        "image_url": "https://media.tenor.com/PZjMZqyfPgcAAAAM/db-tricep-kickback.gif"
    },
    {
        "name": "Tríceps Pulley Inverso",
        "muscle_group": "arms",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2025/01/triceps-invertido.gif"
    },
    {
        "name": "Rosca 21",
        "muscle_group": "arms",
        "difficulty": "adv",
        "image_url": "https://static.wixstatic.com/media/2edbed_e513be8ffeef4d05b30c47b2563a729f~mv2.gif"
    },
    {
        "name": "Rosca Spider",
        "muscle_group": "arms",
        "difficulty": "adv",
        "image_url": "https://static.wixstatic.com/media/2edbed_3e5b17f024444c8da1d30e2f1e7fd6b8~mv2.gif"
    },
    # --- CARDIO / CORE ---
    {
        "name": "Polichinelos (Jumping Jacks)",
        "muscle_group": "cardio",
        "difficulty": "beg",
        "image_url": "https://i.pinimg.com/originals/e0/40/a9/e040a9055c8641419237d642759bb747.gif",
    },
    {
        "name": "Abdominal (Crunches)",
        "muscle_group": "core",
        "difficulty": "beg",
        "image_url": "https://i.pinimg.com/originals/87/5d/7b/875d7b8f896da03b4644566f9f64a748.gif",
    },
    {
        "name": "Prancha (Plank)",
        "muscle_group": "core",
        "difficulty": "adv",
        "image_url": "https://newlabsvita.com.br/wp-content/uploads/2017/08/Prancha-Treinamento-Funcional.jpg",
    },
    {
        "name": "Burpees",
        "muscle_group": "cardio",
        "difficulty": "adv",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2021/04/burpee.gif",
    },
    {
    "name": "Corrida no Lugar",
    "muscle_group": "cardio",
    "difficulty": "beg",
    "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2023/11/31991301-corrida-estacionaria-360.gif"
    },
    {
        "name": "High Knees",
        "muscle_group": "cardio",
        "difficulty": "int",
        "image_url": "https://fitnessprogramer.com/wp-content/uploads/2021/09/Run-in-Place.gif"
    },
    {
        "name": "Mountain Climbers",
        "muscle_group": "cardio",
        "difficulty": "int",
        "image_url": "https://fitnessprogramer.com/wp-content/uploads/2022/07/Cross-Body-Mountain-Climber.gif"
    },
    {
        "name": "Saltos Laterais",
        "muscle_group": "cardio",
        "difficulty": "beg",
        "image_url": "https://ccuuubmtdurkmbeufybi.supabase.co/storage/v1/object/public/animations/3361.gif"
    },
    {
        "name": "Corrida com Elevação de Calcanhar",
        "muscle_group": "cardio",
        "difficulty": "beg",
        "image_url": "https://apilyfta.com/static/GymvisualPNG/30371101-Butt-Kicks-(male)_Cardio_small.png"
    },

    {
        "name": "Salto Vertical",
        "muscle_group": "cardio",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2023/07/box-jump.gif"
    },
    {
        "name": "Abdominal Bicicleta",
        "muscle_group": "core",
        "difficulty": "int",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2024/08/abdominal-bicicleta.gif"
    },
    {
        "name": "Elevação de Pernas",
        "muscle_group": "core",
        "difficulty": "adv",
        "image_url": "https://www.mundoboaforma.com.br/wp-content/uploads/2021/03/abdominal-no-chao-com-elevacao-de-pernas-esticadas.gif"
    },
    {
        "name": "Prancha Lateral (Side Plank)",
        "muscle_group": "core",
        "difficulty": "int",
        "image_url": "https://media.tenor.com/r9cqd_wnQmMAAAAM/noequipmentexercisesmen-sideplanks.gif"
    },
    {
        "name": "Abdominal Infra",
        "muscle_group": "core",
        "difficulty": "beg",
        "image_url": "https://www.hipertrofia.org/blog/wp-content/uploads/2019/04/abdominal-invertido-com-pernas-na-vertical.gif"
    },
    {
        "name": "Abdominal Oblíquo",
        "muscle_group": "core",
        "difficulty": "beg",
        "image_url": "https://newlife.com.cy/wp-content/uploads/2019/12/06351301-Oblique-Crunches-Floor_waist_360.gif"
    },
    {
        "name": "Prancha com Elevação de Braço",
        "muscle_group": "core",
        "difficulty": "adv",
        "image_url": "https://liftmanual.com/wp-content/uploads/2023/04/plank-arm-lifts.gif"
    },
    {
        "name": "Hollow Hold",
        "muscle_group": "core",
        "difficulty": "adv",
        "image_url": "https://liftmanual.com/wp-content/uploads/2023/04/hollow-rock.gif"
    }

]



def run():
    print(" Limpando exercícios antigos...")
    # ATENÇÃO: Isso apaga todos os exercícios existentes para recriar com links novos
    Exercise.objects.all().delete()
    print(" Banco limpo.")

    print(" Iniciando carga de novos exercícios...")
    created_count = 0
    
    for item in exercises_data:
        Exercise.objects.create(
            name=item["name"],
            muscle_group=item["muscle_group"],
            difficulty=item["difficulty"],
            image_url=item["image_url"]
        )
        created_count += 1
        print(f"   Criado: {item['name']}")

    print(f"--- FIM ---")
    print(f"🎉 {created_count} exercícios cadastrados com sucesso!")


if __name__ == "__main__":
    run()
