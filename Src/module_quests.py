from header_quests import *

quests = [

    ("introduction_default", "Rest in {s59}", 0,
        "{!}."),
    ("introduction_default_search", "Search for information on the brother's whereabouts", 0,
        "{!}."),
    ("introduction_default_search_1", "Search the village of {s59}", 0,
        "{!}."),
    ("introduction_default_search_2", "Search the village of {s59}", 0,
        "{!}."),
    ("introduction_default_search_3", "Search the village of {s59}", 0,
        "{!}."),
    ("introduction_waiting", "Wait for a message from {s58}", 0,
        "{!}."),
    ("introduction_confrontation", "Confront Cerval Phinius", 0,
        "{!}."),

    ("swear_vassalage_fief", "Swear Vassalage to {s62}", qf_random_quest,
        "{!}{s62} proposed that you pledge allegience to him, you would be granted {s11} in exchange."),

    ("persuade_lord_vassalage", "Persuade {s62}", qf_random_quest,
        "{!}Persuade {s62} of becoming the vassal of {s11}."),

    ("visit_center_new_owner", "Visit {s59}", qf_random_quest,
        "{!}As the newly appointed owner of {s59} you should head to the center to make yourself known and arrange the details of your fiefdom."),

    ("lord_gather_vassals", "{s58} summons his vassals to aid him in his campaign", qf_random_quest,
        "{!}{s58} is gathering his vassals and ask that you join his party at the earliest time."),

    ("village_deliver_grain", "Deliver grain to the village elder of {s59}", qf_random_quest,
        "{!}"),
    ("village_deliver_rare_good", "Deliver {s11} to {s62}", qf_random_quest,
        "{!}"),
    ("village_negociate_trade_arrangement", "Arrange a trade agreement for {s62}", qf_random_quest,
        "{!}"),
    ("village_hunt_notorious_bandit", "Hunt a notorious bandit near {s62}", qf_random_quest,
        "{!}"),
    ("village_persuade_mercenaries_leave", "Persuade troublesome mercenaries to leave {s62}", qf_random_quest,
        "{!}"),
    ("village_purchase_surplus_goods", "Find a buyer for the surplus goods from {s62}", qf_random_quest,
        "{!}"),

    ("town_remove_mercenaries", "Persuade troublesome mercenaries to leave {s62}", qf_random_quest,
        "{!}"),
    
    ("quests_end", "Quests End", 0, "{!}."),
]
