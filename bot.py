import json
import os
import random
import time
import urllib.error
import urllib.parse
import urllib.request

TOKEN = ""
API_URL = f"https://api.telegram.org/bot{TOKEN}"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROFILES_FILE = os.path.join(BASE_DIR, "player_profiles.json")

QUESTIONS = [
    {
        "answers": {"portal 2"},
        "display_name": "Portal 2",
        "hints": [
            "Головоломка от первого лица с портальной пушкой и чёрным юмором.",
            "Один из главных антагонистов — саркастичный ИИ, а в кооперативе играют два робота.",
            "Действие разворачивается в заброшенном комплексе Aperture Science, а в финале звучит опера.",
        ],
    },
    {
        "answers": {"the witcher 3", "the witcher 3 wild hunt", "witcher 3"},
        "display_name": "The Witcher 3: Wild Hunt",
        "hints": [
            "Ролевой экшен в открытом мире с охотой на чудовищ и карточной мини-игрой внутри.",
            "Главный герой — охотник на монстров с двумя мечами и серебряным медальоном.",
            "Речь о Геральте из Ривии, поиске Цири и партии в гвинт в тавернах.",
        ],
    },
    {
        "answers": {"hades"},
        "display_name": "Hades",
        "hints": [
            "Динамичный изометрический «рогалик» с мифологией и быстрыми забегами.",
            "Во время каждой попытки пробиться наверх герою помогают благословения олимпийских богов.",
            "Главный герой — Загрей, сын Аида, пытающийся выбраться из Подземного царства.",
        ],
    },
    {
        "answers": {"minecraft"},
        "display_name": "Minecraft",
        "hints": [
            "Песочница с процедурной генерацией мира и строительством из блоков.",
            "Ночью появляются зомби, скелеты и существа, которые шипят и взрываются рядом с игроком.",
            "Культовый проект с измерениями Верхний мир, Незер и Край, где живёт Эндер-дракон.",
        ],
    },
    {
        "answers": {"elden ring"},
        "display_name": "Elden Ring",
        "hints": [
            "Сложный ролевой экшен в открытом мире в сеттинге тёмного фэнтези без лишних подсказок.",
            "Игрок исследует Междуземье на призывном скакуне и сражается с полубогами.",
            "Проект от FromSoftware при участии Джорджа Мартина в создании лора.",
        ],
    },
    {
        "answers": {"cyberpunk 2077", "cyberpunk"},
        "display_name": "Cyberpunk 2077",
        "hints": [
            "Научно-фантастическая RPG от первого лица в неоновом городе корпораций.",
            "В бою и прокачке используются импланты-киберware, скрипты взлома и огнестрел.",
            "Действие происходит в Найт-Сити, а в голове героя живёт Джонни Сильверхэнд.",
        ],
    },
    {
        "answers": {"red dead redemption 2", "rdr2"},
        "display_name": "Red Dead Redemption 2",
        "hints": [
            "Сюжетный вестерн в открытом мире о конце XIX века.",
            "История о банде преступников, которым всё сложнее найти место в меняющемся мире.",
            "Главный герой — Артур Морган из банды Датча ван дер Линде.",
        ],
    },
    {
        "answers": {"hollow knight"},
        "display_name": "Hollow Knight",
        "hints": [
            "2D-метроидвания с ручной графикой, точным платформингом и сложными боссами.",
            "Действие разворачивается в огромном подземном королевстве насекомых.",
            "Речь о Халлоунесте, где молчаливый рыцарь сражается гвоздём.",
        ],
    },
    {
        "answers": {"grand theft auto v", "gta 5", "gta v"},
        "display_name": "Grand Theft Auto V",
        "hints": [
            "Криминальный экшен в открытом мире с переключением между тремя героями.",
            "В игре есть погони, ограбления и большая сатира на современную жизнь.",
            "Действие идёт в Лос-Сантосе с Майклом, Франклином и Тревором.",
        ],
    },
    {
        "answers": {"skyrim", "the elder scrolls v skyrim", "the elder scrolls 5 skyrim"},
        "display_name": "The Elder Scrolls V: Skyrim",
        "hints": [
            "Культовая фэнтези-RPG с открытым миром, модами и мемом про скрытного лучника.",
            "Протагонист поглощает души драконов и использует Крики.",
            "Действие происходит на севере Тамриэля, где герой носит титул Довакина.",
        ],
    },
    {
        "answers": {"counter strike 2", "cs2", "counter-strike 2"},
        "display_name": "Counter-Strike 2",
        "hints": [
            "Соревновательный раундовый тактический шутер две команды на команду.",
            "Здесь важны не только стрельба, но и экономика раундов с контролем карты.",
            "Обновление шутера от Valve на движке Source 2 с картами Dust II и Mirage.",
        ],
    },
    {
        "answers": {"dota 2", "dota"},
        "display_name": "Dota 2",
        "hints": [
            "Командная MOBA 5 на 5, где на разных концах карты стоят два Трона.",
            "В матчах есть роли керри, саппорта и мидера, а также руны и курьер.",
            "Игра от Valve с героями вроде Invoker, Pudge и Phantom Assassin.",
        ],
    },
    {
        "answers": {"baldurs gate 3", "baldur's gate 3", "bg3"},
        "display_name": "Baldur's Gate 3",
        "hints": [
            "Пошаговая партийная RPG, близкая к настольным ролевым системам.",
            "Сюжет и бои завязаны на выборы, броски кубиков, спутников и смекалку.",
            "Игра от Larian Studios, где героям в голову внедрили личинок иллитидов.",
        ],
    },
    {
        "answers": {"dark souls", "dark souls 1", "dark souls remastered"},
        "display_name": "Dark Souls",
        "hints": [
            "Знаковая экшен-RPG в тёмном фэнтези, прославившаяся кострами и жёсткими боссами.",
            "При гибели теряешь души и получаешь одну попытку вернуть их до следующей смерти.",
            "Действие проходит в Лордране и связано с поддержанием Первого пламени.",
        ],
    },
    {
        "answers": {"terraria"},
        "display_name": "Terraria",
        "hints": [
            "Двухмерная приключенческая песочница с добычей ресурсов, крафтом и боссами.",
            "В мире есть разные биомы, подземные ярусы и переход в сложный режим Hardmode.",
            "Игру часто называют 2D-аналогом Minecraft со слизнями, NPC и Стеной плоти.",
        ],
    },
    {
        "answers": {"stardew valley"},
        "display_name": "Stardew Valley",
        "hints": [
            "Уютная ролевая игра про ферму, смену сезонов, рыбалку и дружбу с жителями.",
            "Можно выращивать урожай, ходить в шахты, держать животных и восстановить клуб.",
            "Создана одним разработчиком (ConcernedApe) и проходит в городке Пеликан.",
        ],
    },
    {
        "answers": {"god of war", "god of war 2018"},
        "display_name": "God of War (2018)",
        "hints": [
            "Приключенческий экшен одним непрерывным кадром со сменой мифологии на скандинавскую.",
            "Главное оружие героя — топор, который возвращается в руку после броска.",
            "История о Кратосе и его сыне Атрее в пути к вершине Йотунхейма.",
        ],
    },
    {
        "answers": {"resident evil 4", "re4"},
        "display_name": "Resident Evil 4",
        "hints": [
            "Экшен-хоррор с видом из-за плеча и знаменитым чемоданчиком для инвентаря.",
            "Серия отошла от классических зомби в сторону заражённых жителей и паразитов.",
            "Главный герой — Леон Кеннеди, отправленный спасать Эшли в испанскую глубинку.",
        ],
    },
    {
        "answers": {"half life 2", "half-life 2"},
        "display_name": "Half-Life 2",
        "hints": [
            "Культовый научно-фантастический шутер от первого лица с упором на физику и сюжет.",
            "В арсенале есть гравипушка, а противостоять приходится инопланетным силам.",
            "Главные герои — Гордон Фримен и Аликс Вэнс в Сити 17.",
        ],
    },
    {
        "answers": {"bioshock"},
        "display_name": "BioShock",
        "hints": [
            "Ретрофутуристический шутер от первого лица, где стрельба сочетается с плазмидами.",
            "Игроку противостоят Большие Папочки, охраняющие Маленьких Сестричек.",
            "Действие разворачивается в подводном городе Восторг, построенном Эндрю Райаном.",
        ],
    },
    {
        "answers": {"subnautica"},
        "display_name": "Subnautica",
        "hints": [
            "Игра на выживание и исследование подводного мира с постройкой баз.",
            "Каждое погружение упирается в запас кислорода, глубину и гигантских левиафанов.",
            "Герой оказывается на океанической планете 4546B после крушения «Авроры».",
        ],
    },
    {
        "answers": {"celeste"},
        "display_name": "Celeste",
        "hints": [
            "Хардкорный 2D-платформер с мгновенным респавном, рывком и шкалой выносливости.",
            "Механики и сюжет тесно связаны с темой тревожности и борьбы с собой.",
            "Девушка Мэдлин поднимается на гору, встречая свою тёмную копию.",
        ],
    },
    {
        "answers": {"sekiro", "sekiro shadows die twice"},
        "display_name": "Sekiro: Shadows Die Twice",
        "hints": [
            "Экшен в феодальной Японии, построенный на парировании ударов и шкале концентрации.",
            "В бою помогают крюк-кошка, протез синоби и механика воскрешения.",
            "Главный герой — однорукий синоби Волк, защищающий наследника Куро.",
        ],
    },
    {
        "answers": {"civilization vi", "civ 6", "sid meier's civilization vi", "civilization 6"},
        "display_name": "Civilization VI",
        "hints": [
            "Пошаговая глобальная стратегия, где империя проходит путь от древности до космоса.",
            "Города растут за счёт специализированных районов и чудес света на клетках карты.",
            "Победы бывают научными, культурными, военными и дипломатическими.",
        ],
    },
    {
        "answers": {"factorio"},
        "display_name": "Factorio",
        "hints": [
            "Игра про строительство и автоматизацию заводов с видом сверху.",
            "В ход идут конвейеры, манипуляторы, поезда и энергосети, пока местные жуки атакуют.",
            "Главная цель — наладить цепочки производства и запустить ракету в космос.",
        ],
    },
    {
        "answers": {"doom eternal"},
        "display_name": "DOOM Eternal",
        "hints": [
            "Скоростной аренный шутер от первого лица, требующий постоянного движения и агрессии.",
            "Патроны добываются бензопилой, здоровье — добиваниями, а броня — огнемётом.",
            "Палач Рока крошит орды демонов на пути от Ада к Земле.",
        ],
    },
    {
        "answers": {"disco elysium"},
        "display_name": "Disco Elysium",
        "hints": [
            "Сюжетная детективная RPG без привычных боёв на оружие.",
            "Разные черты характера героя спорят друг с другом как отдельные голоса в голове.",
            "Действие идёт в обветшалом районе Ревашоль, где игрок расследует дело в роли детектива.",
        ],
    },
    {
        "answers": {"lethal company"},
        "display_name": "Lethal Company",
        "hints": [
            "Кооперативный хоррор про сбор хлама на заброшенных объектах ради выполнения квоты.",
            "Голосовой чат по близости, фонарики и рации рождают и напряжение, и угар.",
            "Сотрудники «Компании» высаживаются на мрачные луны за металлоломом.",
        ],
    },
    {
        "answers": {"persona 5", "persona 5 royal"},
        "display_name": "Persona 5",
        "hints": [
            "Стильная пошаговая JRPG, сочетающая школьную жизнь и вылазки по подземельям.",
            "Днём герой учится, общается и планирует время, а по ночам меняет сердца злодеев.",
            "История о Призрачных похитителях сердец в Токио.",
        ],
    },
    {
        "answers": {"control"},
        "display_name": "Control",
        "hints": [
            "Сверхъестественный шутер от третьего лица с телекинезом и трансформируемым оружием.",
            "Всё происходит внутри меняющегося здания бюро, полного аномальных предметов.",
            "Джесси Фейден становится новым директором Федерального бюро контроля.",
        ],
    },
    {
        "answers": {"metro exodus"},
        "display_name": "Metro Exodus",
        "hints": [
            "Постапокалиптический шутер от первого лица с выживанием и крафтом на ходу.",
            "Герои путешествуют через всю разрушенную страну на паровозе «Аврора».",
            "Продолжение истории Артёма и Анны за пределами московского метро.",
        ],
    },
    {
        "answers": {"among us"},
        "display_name": "Among Us",
        "hints": [
            "Многопользовательская социальная игра на дедукцию и общение в команде.",
            "Экипаж чинит корабль и ищет предателей, а те устраивают саботажи и устраняют игроков.",
            "Персонажи в разноцветных скафандрах собираются на экстренные собрания.",
        ],
    },
    {
        "answers": {"valorant"},
        "display_name": "Valorant",
        "hints": [
            "Командный тактический шутер 5 на 5 с установкой или обезвреживанием устройства.",
            "У каждого агента есть уникальные способности (дымы, флешки, разведка, ульта).",
            "Соревновательный шутер от Riot Games с рангами и персонажами вроде Jett и Phoenix.",
        ],
    },
    {
        "answers": {"overwatch 2", "overwatch"},
        "display_name": "Overwatch 2",
        "hints": [
            "Командный геройский шутер от первого лица с разделением на танк, урон и поддержку.",
            "Матчи проходят на разных режимах вроде сопровождения груза и контроля точек.",
            "Игра от Blizzard с героями вроде Tracer, Reinhardt и Mercy.",
        ],
    },
    {
        "answers": {"cuphead"},
        "display_name": "Cuphead",
        "hints": [
            "Сложный ран-энд-ган платформер в стиле мультфильмов 1930-х годов.",
            "Большая часть игры состоит из напряжённых боёв с боссами и парирования розовых атак.",
            "Главные герои — братья с чашками вместо голов, проигравшие душу Дьяволу.",
        ],
    },
    {
        "answers": {"it takes two"},
        "display_name": "It Takes Two",
        "hints": [
            "Приключенческий кооператив строго для двоих игроков с постоянной сменой механик.",
            "Каждый уровень меняет жанр и способности напарников — от платформинга до мини-игр.",
            "История Коди и Мэй, превращённых в кукол и направляемых книгой доктора Хакима.",
        ],
    },
    {
        "answers": {"bioshock infinite"},
        "display_name": "BioShock Infinite",
        "hints": [
            "Сюжетный шутер от первого лица в летающем городе в облаках.",
            "По локациям можно перемещаться на аэротрассе, а напарница помогает с припасами и разрывами.",
            "Букер Девитт отправляется в Колумбию, чтобы спасти девушку по имени Элизабет.",
        ],
    },
    {
        "answers": {"outer wilds"},
        "display_name": "Outer Wilds",
        "hints": [
            "Игра про исследование небольшой звёздной системы во временной петле длиной 22 минуты.",
            "Главный прогресс здесь — знания и зацепки из записей древней расы номаев.",
            "Игрок летает между маленькими планетами на деревянном корабле, пока солнце идёт к взрыву.",
        ],
    },
    {
        "answers": {"fallout new vegas"},
        "display_name": "Fallout: New Vegas",
        "hints": [
            "Культовая постапокалиптическая RPG в пустыне Мохаве с глубокими фракциями и репутацией.",
            "Курьер получает пулю в голову в начале пути и отправляется разбираться, кто за этим стоит.",
            "Разработана Obsidian Entertainment вокруг дамбы Гувера, Легиона Цезаря и НКР.",
        ],
    },
    {
        "answers": {"undertale"},
        "display_name": "Undertale",
        "hints": [
            "Необычная пиксельная RPG, где почти каждого монстра можно пощадить вместо убийства.",
            "Бои сочетают пошаговый выбор и уклонение от атак в стиле bullet hell.",
            "Ребёнок падает в подземный мир монстров, где запоминаются Флауи, Санс и Папирус.",
        ],
    },
]

sessions: dict[int, dict] = {}


def load_profiles() -> dict[str, dict]:
    if not os.path.exists(PROFILES_FILE):
        return {}
    try:
        with open(PROFILES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_profiles(data: dict[str, dict]) -> None:
    tmp_path = PROFILES_FILE + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp_path, PROFILES_FILE)


profiles: dict[str, dict] = load_profiles()


def xp_needed_for_level(level: int) -> int:
    return 100 + (level - 1) * 50


def get_or_create_profile(user: dict) -> dict:
    uid = str(user["id"])
    username = user.get("username") or ""
    first_name = user.get("first_name") or "Игрок"
    display = f"@{username}" if username else first_name

    if uid not in profiles:
        profiles[uid] = {
            "name": display,
            "level": 1,
            "xp": 0,
            "total_points": 0,
            "solved_count": 0,
            "rounds_played": 0,
        }
        save_profiles(profiles)
    else:
        profiles[uid]["name"] = display

    return profiles[uid]


def add_xp_and_points(profile: dict, points: int) -> int:
    profile["total_points"] += points
    profile["xp"] += points
    profile["solved_count"] += 1

    levels_gained = 0
    while profile["xp"] >= xp_needed_for_level(profile["level"]):
        profile["xp"] -= xp_needed_for_level(profile["level"])
        profile["level"] += 1
        levels_gained += 1

    save_profiles(profiles)
    return levels_gained


def format_profile_text(profile: dict) -> str:
    need = xp_needed_for_level(profile["level"])
    return "\n".join(
        [
            f"Профиль: {profile['name']}",
            f"Уровень: {profile['level']}",
            f"Опыт до след. уровня: {profile['xp']} / {need} XP",
            f"Всего очков: {profile['total_points']}",
            f"Угадано игр: {profile['solved_count']}",
            f"Сыграно раундов: {profile['rounds_played']}",
        ]
    )


def api_request(method: str, params: dict | None = None, timeout: int = 35) -> dict:
    url = f"{API_URL}/{method}"
    data = None
    if params is not None:
        encoded = {}
        for k, v in params.items():
            encoded[k] = json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else str(v)
        data = urllib.parse.urlencode(encoded, encoding="utf-8", errors="replace").encode("utf-8")

    req = urllib.request.Request(url, data=data, method="POST" if data is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code}: {body}") from e


def register_bot_commands() -> None:
    try:
        api_request(
            "setMyCommands",
            {
                "commands": [
                    {"command": "start", "description": "Начать игру"},
                    {"command": "quiz", "description": "Новый раунд викторины"},
                    {"command": "profile", "description": "Открыть профиль и уровень"},
                ]
            },
        )
    except Exception:
        pass


def calc_reward(hints_shown: int) -> int:
    return max(10, 40 - (hints_shown - 1) * 10)


def start_keyboard() -> dict:
    return {
        "inline_keyboard": [
            [{"text": "Начать квиз", "callback_data": "quiz:start"}],
            [{"text": "Профиль", "callback_data": "quiz:profile"}],
        ]
    }


def game_keyboard() -> dict:
    return {
        "inline_keyboard": [
            [
                {"text": "Ещё подсказка", "callback_data": "quiz:hint"},
                {"text": "Сдаться", "callback_data": "quiz:skip"},
            ],
            [
                {"text": "Профиль", "callback_data": "quiz:profile"},
            ],
        ]
    }


def format_question_text(state: dict, profile: dict) -> str:
    q = QUESTIONS[state["order"][state["idx"]]]
    hints_shown = state["hints_shown"]
    reward = calc_reward(hints_shown)
    lines = [
        f"Ур. {profile['level']} | Вопрос {state['idx'] + 1} из {len(state['order'])} | Очки раунда: {state['score']}",
        f"Награда за верный ответ сейчас: +{reward} очков/XP",
        "Важно: пиши название игры на английском языке.",
        "",
    ]
    for i in range(hints_shown):
        lines.append(f"Подсказка {i + 1}: {q['hints'][i]}")
    lines.append("")
    lines.append("Напиши название игры на английском в чат:")
    return "\n".join(lines)


def start_session(user_id: int) -> None:
    order = list(range(len(QUESTIONS)))
    random.shuffle(order)
    sessions[user_id] = {
        "score": 0,
        "order": order,
        "idx": 0,
        "hints_shown": 1,
    }


def send_message(chat_id: int, text: str, reply_markup: dict | None = None) -> None:
    params = {"chat_id": chat_id, "text": text}
    if reply_markup is not None:
        params["reply_markup"] = reply_markup
    api_request("sendMessage", params)


def edit_message_text(chat_id: int, message_id: int, text: str, reply_markup: dict | None = None) -> None:
    params = {"chat_id": chat_id, "message_id": message_id, "text": text}
    if reply_markup is not None:
        params["reply_markup"] = reply_markup
    api_request("editMessageText", params)


def answer_callback(callback_query_id: str, text: str = "", show_alert: bool = False) -> None:
    params = {"callback_query_id": callback_query_id, "show_alert": show_alert}
    if text:
        params["text"] = text
    api_request("answerCallbackQuery", params)


def safe_answer_callback(callback_query_id: str, text: str = "", show_alert: bool = False) -> None:
    try:
        answer_callback(callback_query_id, text=text, show_alert=show_alert)
    except Exception:
        pass


def safe_edit_message_text(chat_id: int, message_id: int, text: str, reply_markup: dict | None = None) -> None:
    try:
        edit_message_text(chat_id, message_id, text, reply_markup=reply_markup)
    except Exception as e:
        if "message is not modified" not in str(e):
            raise


def handle_message(msg: dict) -> None:
    user = msg.get("from")
    chat = msg.get("chat")
    text = msg.get("text")
    if not user or not chat or not isinstance(text, str):
        return

    user_id = user["id"]
    chat_id = chat["id"]
    cleaned = text.strip()
    profile = get_or_create_profile(user)

    if cleaned in ("/profile",) or cleaned.startswith("/profile "):
        send_message(chat_id, format_profile_text(profile), start_keyboard())
        return

    if cleaned in ("/start", "/quiz") or cleaned.startswith(("/start ", "/quiz ")):
        start_session(user_id)
        send_message(chat_id, format_question_text(sessions[user_id], profile), game_keyboard())
        return

    if cleaned.startswith("/"):
        return

    state = sessions.get(user_id)
    if not state:
        return

    q = QUESTIONS[state["order"][state["idx"]]]
    user_guess = " ".join(cleaned.lower().replace(":", " ").split())

    if user_guess not in q["answers"]:
        send_message(
            chat_id,
            "Не угадал. Напоминаю: писать нужно на английском языке. Попробуй ещё или нажми «Ещё подсказка».",
        )
        return

    reward = calc_reward(state["hints_shown"])
    state["score"] += reward
    levels_gained = add_xp_and_points(profile, reward)

    msg_parts = [f"Верно! Это {q['display_name']} (+{reward} очков/XP)."]
    if levels_gained > 0:
        msg_parts.append(f"Новый уровень! Теперь у тебя {profile['level']} уровень.")
    send_message(chat_id, "\n".join(msg_parts))

    state["idx"] += 1
    state["hints_shown"] = 1
    if state["idx"] >= len(state["order"]):
        final_score = state["score"]
        profile["rounds_played"] += 1
        save_profiles(profiles)
        del sessions[user_id]
        send_message(
            chat_id,
            f"Квиз пройден! Очков за раунд: {final_score}.\n"
            f"Твой уровень: {profile['level']} | Всего очков: {profile['total_points']}.\n"
            f"Напиши /quiz, чтобы сыграть снова, или /profile для профиля.",
            start_keyboard(),
        )
        return

    send_message(chat_id, format_question_text(state, profile), game_keyboard())


def handle_callback(cb: dict) -> None:
    cb_id = cb["id"]
    user = cb.get("from")
    message = cb.get("message")
    data = cb.get("data", "")
    if not user or not message:
        return

    user_id = user["id"]
    chat_id = message["chat"]["id"]
    message_id = message["message_id"]
    profile = get_or_create_profile(user)

    if data == "quiz:profile":
        safe_answer_callback(cb_id)
        send_message(chat_id, format_profile_text(profile), start_keyboard())
        return

    if data == "quiz:start":
        safe_answer_callback(cb_id)
        start_session(user_id)
        send_message(chat_id, format_question_text(sessions[user_id], profile), game_keyboard())
        return

    state = sessions.get(user_id)
    if not state:
        safe_answer_callback(cb_id, "Начни игру через /quiz", show_alert=True)
        return

    q = QUESTIONS[state["order"][state["idx"]]]

    if data == "quiz:hint":
        if state["hints_shown"] >= len(q["hints"]):
            safe_answer_callback(cb_id, "Все подсказки уже открыты!", show_alert=True)
            return
        state["hints_shown"] += 1
        safe_answer_callback(cb_id)
        safe_edit_message_text(chat_id, message_id, format_question_text(state, profile), game_keyboard())
        return

    if data == "quiz:skip":
        safe_answer_callback(cb_id)
        safe_edit_message_text(chat_id, message_id, f"Пропущено. Это была игра {q['display_name']}.")

        state["idx"] += 1
        state["hints_shown"] = 1
        if state["idx"] >= len(state["order"]):
            final_score = state["score"]
            profile["rounds_played"] += 1
            save_profiles(profiles)
            del sessions[user_id]
            send_message(
                chat_id,
                f"Раунд завершён! Очков за раунд: {final_score}.\n"
                f"Твой уровень: {profile['level']} | Всего очков: {profile['total_points']}.\n"
                f"Напиши /quiz для новой игры или /profile для профиля.",
                start_keyboard(),
            )
            return

        send_message(chat_id, format_question_text(state, profile), game_keyboard())


def main() -> None:
    offset = 0
    register_bot_commands()
    print(f"Бот запущен ({len(QUESTIONS)} вопросов, профили и уровни активны). Жду /start в Telegram...")
    while True:
        try:
            res = api_request("getUpdates", {"offset": offset, "timeout": 25}, timeout=35)
            if not res.get("ok"):
                time.sleep(2)
                continue

            for update in res.get("result", []):
                offset = update["update_id"] + 1
                if "message" in update:
                    handle_message(update["message"])
                elif "callback_query" in update:
                    handle_callback(update["callback_query"])
        except Exception as e:
            print(f"Ошибка соединения/цикла: {e}")
            time.sleep(3)


if __name__ == "__main__":
    main()