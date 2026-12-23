from header_common import *
from header_operations import *
from header_parties import *
from header_items import *
from header_skills import *
from header_triggers import *
from header_troops import *
from header_music import *
from module_constants import *

daily = 1           # 1
weekly = daily*7    # 7
monthly = daily*30  # 30
yearly = daily*365  # 

simple_triggers = [

    (monthly*2, # Parties trigger
        [
            (try_for_range, ":party_no", centers_begin, centers_end),
                (call_script, "script_party_recruit_troops", ":party_no"),
                (assign, ":num_recruited", reg0),
                (val_mul, ":num_recruited", -1),
                (call_script, "script_party_modify_population", ":party_no", ":num_recruited"),
                
                # Generate bandits
                # (store_random_in_range, ":rand", 0, 50),
                # (try_begin), # Generate bandits more often if center prosperity is low
                #     (le, ":rand", 3),
                (call_script, "script_party_spawn_bandits", ":party_no"),
                # (try_end),
            (try_end),
        ]),
    
    (monthly, # Parties trigger
        [
            (try_for_parties, ":party_no"),
                (party_is_active, ":party_no"),
                (party_get_slot, ":party_type", ":party_no", slot_party_type),
                (try_begin),
                    (is_between, ":party_type", spt_village, spt_fort), # Need to move this part in a trigger for centers

                    (try_for_range, ":slot", slot_party_item_consumed_begin, slot_party_item_last_produced_end),
                        (party_set_slot, ":party_no", ":slot", 0),
                    (try_end),

                    (call_script, "script_party_process_ressources", ":party_no"), # Made in the same way as faction political calculations
                    (call_script, "script_party_process_production", ":party_no"),
                    (call_script, "script_party_process_consumption", ":party_no"),
                    (call_script, "script_party_process_population", ":party_no"),
                    (call_script, "script_party_process_taxes", ":party_no"),
                    (call_script, "script_party_process_buildings", ":party_no", monthly),
                    (call_script, "script_party_process_building_constructions", ":party_no"),
                    (call_script, "script_party_process_attached_parties", ":party_no"),
                    (call_script, "script_party_process_prisoners", ":party_no"),
                    (call_script, "script_party_process_events", ":party_no"),

                    (try_begin),
                        (eq, ":party_type", spt_town),
                        (call_script, "script_party_process_mercenaries", ":party_no"),
                    (try_end),

                (else_try),
                    (eq, ":party_type", spt_bandit),
                    (call_script, "script_party_process_bandit", ":party_no"),
                (else_try),
                    (eq, ":party_type", spt_camp),
                    (call_script, "script_party_process_camp", ":party_no"),
                (try_end),
                (call_script, "script_party_sort_troops", ":party_no", 2),
            (try_end),

            (store_random_in_range, "$g_daily_random", 0, daily_random_max),
        ]),

    (weekly,
        [
            (try_for_parties, ":party_no"),
                (party_is_active, ":party_no"),
                (party_get_slot, ":party_type", ":party_no", slot_party_type),

                (try_begin),
                    (eq, ":party_type", spt_patrol),
                    (call_script, "script_party_patrol_process", ":party_no"),
                (else_try),
                    (eq, ":party_type", spt_caravan),
                    (call_script, "script_party_caravan_process", ":party_no"),
                (else_try),
                    (eq, ":party_type", spt_civilian),
                    (call_script, "script_party_civilian_process", ":party_no"),
                (else_try),
                    (this_or_next|eq, ":party_type", spt_traveller),
                    (eq, ":party_type", spt_wanderer),
                    (call_script, "script_party_generic_process", ":party_no"),
                (else_try),
                    (eq, ":party_type", spt_war_party),
                    (call_script, "script_party_get_holding_center", ":party_no"),
                    (assign, ":cur_town", reg0),
                    (try_begin),
                        (is_between, ":cur_town", centers_begin, centers_end),
                        (call_script, "script_party_does_center_business", ":party_no", ":cur_town"),
                    (try_end),
                (else_try),
                    (eq, ":party_type", spt_garrison),
                    (call_script, "script_party_garrison_process", ":party_no"),
                (try_end),
            (try_end),
        ]),
    
    (daily*6, # Sieges
        [
            (try_for_parties, ":party_no"),
                (party_is_active, ":party_no"),
                (party_get_slot, ":party_type", ":party_no", slot_party_type),
                (try_begin),
                    (is_between, ":party_type", spt_village, spt_fort),
                    (try_begin),
                        (party_get_slot, ":besieger", ":party_no", slot_party_besieged_by),
                        (ge, ":besieger", 0),
                        (try_begin),
                            (neg|party_is_active, ":besieger"),
                            (call_script, "script_party_lift_siege", ":party_no"),
                            # (party_set_slot, ":party_no", slot_party_besieged_by, -1),
                        (else_try),
                            (store_distance_to_party_from_party, ":dist", ":party_no", ":besieger"),
                            (gt, ":dist", 6),
                            # (party_get_slot, ":leader", ":besieger", slot_party_leader),
                            # (troop_get_slot, ":current_behavior", ":leader", slot_troop_behavior),
                            # (troop_get_slot, ":current_object", ":leader", slot_troop_behavior_object),
                            
                            # (this_or_next|neq, ":current_behavior", tai_attacking_center),
                            # (neq, ":current_object", ":party_no"),
                            (call_script, "script_party_lift_siege", ":party_no"),
                            # (party_set_slot, ":party_no", slot_party_besieged_by, -1),
                        (else_try),
                            (call_script, "script_party_damage_random_buildings", ":party_no", 1),
                        (try_end),
                    (try_end),
                # (else_try),
                    # (eq, ":party_type", spt_war_party),
                (try_end),
            (try_end),
        ]),
    
    (daily*2, # Reinforcements transfering
        [
            (try_for_parties, ":party_no"),
                (party_is_active, ":party_no"),
                (party_get_slot, ":party_type", ":party_no", slot_party_type),

                (store_faction_of_party, ":party_faction", ":party_no"),

                (try_begin),
                    (eq, ":party_type", spt_convoy),
                    (party_slot_eq, ":party_no", slot_party_mission, spm_reinforce),
                    
                    (try_begin),
                        (get_party_ai_object, ":object", ":party_no"),

                        (try_begin),
                            (is_between, ":object", centers_begin, centers_end),
                            (store_faction_of_party, ":center_faction", ":object"),
                            (neq, ":center_faction", ":party_faction"),
                            (store_relation, ":rel", ":center_faction", ":party_faction"),
                            (lt, ":rel", relation_neutral),

                            (party_get_slot, ":origin_party", ":party_no", slot_party_origin_center),
                            (neq, ":object", ":origin_party"),
                            (party_set_slot, ":party_no", slot_party_mission_object, ":origin_party"),
                            
                            (party_set_ai_behavior, ":party_no", ai_bhvr_travel_to_party),
                            (party_set_ai_object, ":party_no", ":origin_party"),
                        (else_try),
                            (party_get_cur_town, ":cur_town", ":party_no"),
                            (eq, ":object", ":cur_town"),
                            (call_script, "script_party_transfer_members_to_party", ":party_no", ":cur_town", 1),
                            (remove_party, ":party_no"),
                        (try_end),
                    (try_end),
                (else_try),
                (try_end),
            (try_end),
        ]),
    
    # (0.5,
        # [
            # (call_script, "script_get_current_day"),
            # (assign, ":day", reg0),
            # (store_div, ":long_years", 1461), # 1461 = 365.25*4 (4 whole years)
            # (val_sub, ":day_of_year", ":long_year"), # Remove excess days from years with 366 days
            # (store_mod, ":day_of_year", ":day", 365),
            # (store_add, ":offset_day_of_year", ":day_of_year", 40),
            # (val_mod, ":offset_day_of_year", 365), # We use an offset to move the end of the year winter to a value of 0
            # (store_mul, ":season", ":offset_day_of_year", 4),
            # (val_div, ":season", 365),
            
            # (assign, ":cloud_base", 50),
            # (assign, ":cloud_variant", 50),
            # (assign, ":cloud_spike", 20),
            
            # (try_begin),
                # (eq, ":season", 0),
                # (assign, ":cloud_base", 40),
                # (assign, ":cloud_variant", 25),
                # (assign, ":cloud_spike", 4),
            # (else_try),
                # (eq, ":season", 1),
                # (assign, ":cloud_base", 30),
                # (assign, ":cloud_variant", 50),
                # (assign, ":cloud_spike", 2),
            # (else_try),
                # (eq, ":season", 2),
                # (assign, ":cloud_base", 20),
                # (assign, ":cloud_variant", 10),
                # (assign, ":cloud_spike", 20),
            # (else_try),
                # (eq, ":season", 3),
                # (assign, ":cloud_base", 60),
                # (assign, ":cloud_variant", 40),
                # (assign, ":cloud_spike", 6),
            # (try_end),
            
            # (party_get_current_terrain, ":terrain", "$g_player_party"),
            # (try_begin),
                # (this_or_next|eq, ":terrain", rt_snow),
                # (eq, ":terrain", rt_snow_forest),
                # (val_add, ":cloud_base", 5),
                # (val_add, ":cloud_variant", 10),
                # (val_add, ":cloud_spike", -5),
            # (else_try),
                # (this_or_next|eq, ":terrain", rt_steppe),
                # (eq, ":terrain", rt_steppe_forest),
                # (val_add, ":cloud_base", -5),
                # (val_add, ":cloud_variant", -10),
                # (val_add, ":cloud_spike", 5),
            # (else_try),
                # (this_or_next|eq, ":terrain", rt_desert),
                # (eq, ":terrain", rt_desert_forest),
                # (val_add, ":cloud_base", -50),
                # (val_add, ":cloud_variant", -50),
                # (val_add, ":cloud_spike", -20),
            # (else_try),
                
            # (try_end),
            
            # (val_clamp, ":cloud_base", 0, 100),
            # (val_clamp, ":cloud_variant", 0, 100),
            # (val_clamp, ":cloud_spike", 2, 100),
            
            # (try_begin),
                # (this_or_next|eq, ":terrain", rt_forest),
                # (this_or_next|eq, ":terrain", rt_snow_forest),
                # (this_or_next|eq, ":terrain", rt_steppe_forest),
                # (eq, ":terrain", rt_desert_forest),
                # (val_mul, ":cloud_spike", 3),
                # (val_div, ":cloud_spike", 2),
                # (val_add, ":cloud_variant", 10),
            # (try_end),
            
            # (store_mul, ":cloud", "$g_global_cloud_amount", ":cloud_base"),
            # (store_random_in_range, ":variant", 0, ":cloud_variant"),
            # (val_add, ":cloud", ":variant"),
            
        # ]),
    
    (0.1, # Weather
        [
            (try_for_parties, ":party_no"),
                (neq, ":party_no", "$g_player_party"),
                (party_is_active, ":party_no"),

                (party_get_cur_town, ":cur_town", ":party_no"),
                (try_begin),
                    (this_or_next|is_between, ":cur_town", centers_begin, centers_end),
                    (is_between, ":cur_town", camps_begin, camps_end),
                    (try_begin),
                        (neg|party_slot_eq, ":party_no", slot_party_visiting_center, ":cur_town"),
                        (party_get_attached_to, ":cur_attached_town", ":party_no"),
                        (lt, ":cur_attached_town", 1),
                        (party_get_num_companions, ":num_troops", ":party_no"),
                        (gt, ":num_troops", 0),
                        (call_script, "script_party_enter_center", ":party_no", ":cur_town"),
                    (try_end),
                (else_try),
                    (party_set_slot, ":party_no", slot_party_visiting_center, -1),
                (try_end),
            (try_end),

            (get_global_haze_amount, ":haze"),
            (get_global_cloud_amount, ":cloud"),
            (val_mul, ":haze", 9),
            (val_mul, ":cloud", 9),
            (val_add, ":haze", "$g_global_haze_amount"),
            (val_div, ":haze", 10),
            (val_add, ":cloud", "$g_global_cloud_amount"),
            (val_div, ":cloud", 10),
            (set_global_haze_amount, ":haze"),
            (set_global_cloud_amount, ":cloud"),
        ]),

    (0.1, # Player prisoner
        [
            (troop_get_slot, ":player_prisoner", "$g_player_troop", slot_troop_prisoner_of),
            (try_begin),
                (gt, ":player_prisoner", 0),
                (try_begin),
                    (key_is_down, key_space),
                    (jump_to_menu, "mnu_player_prisoner_take_action"),
                (try_end),
                (try_begin),
                    (call_script, "script_get_current_day"),
                    (assign, ":current_day", reg0),
                    (store_add, ":next_message", "$g_player_prisoner_last_message", 30),
                    (gt, ":current_day", ":next_message"),
                    (display_message, "@You are being held captive.", text_color_info),
                    (display_message, "@Hold space to open escape menu.", text_color_info),
                    (assign, "$g_player_prisoner_last_message", ":current_day"),
                (try_end),
                (set_camera_follow_party, ":player_prisoner"),
                (party_set_flags, ":player_prisoner", pf_always_visible, 1),
            (try_end),
        ]),

    (daily,
        [
            # Check player mercenary contract
            (try_begin),
                (troop_get_slot, ":occupation", "$g_player_troop", slot_troop_kingdom_occupation),
                (eq, ":occupation", tko_mercenary),
                (troop_get_slot, ":last_date", "$g_player_troop", slot_troop_mercenary_contract_end_date),
                (call_script, "script_get_current_day"),
                (assign, ":current_day", reg0),
                (gt, ":current_day", ":last_date"),

                (jump_to_menu, "mnu_mercenary_contract_end"),
            (try_end),
            # Check qst_lord_gather_vassals progress
            (try_begin),
                (check_quest_active, "qst_lord_gather_vassals"),
                (quest_get_slot, ":giver_troop", "qst_lord_gather_vassals", slot_quest_giver_troop),
                (try_begin),
                    (is_between, ":giver_troop", npc_heroes_begin, npc_heroes_end),
                    (troop_get_slot, ":giver_party", ":giver_troop", slot_troop_leaded_party),
                    (gt, ":giver_party", 0),
                    (party_is_active, ":giver_party"),
                    (troop_slot_eq, ":giver_troop", slot_troop_gathering, 1),
                (else_try),
                    (call_script, "script_cancel_quest", "qst_lord_gather_vassals"),
                (try_end),
            (try_end),
        ]),
    
    (weekly, # Lord mission
        [
            (call_script, "script_prepare_troop_followers"),
            (try_for_range, ":lord_no", lords_begin, lords_end),
                (troop_get_slot, ":occupation", ":lord_no", slot_troop_kingdom_occupation),
                (neg|troop_slot_ge, ":lord_no", slot_troop_prisoner_of, 0), # Do not process prisoners
                (try_begin),
                    (eq, ":occupation", tko_mercenary),
                    (troop_get_slot, ":last_date", ":lord_no", slot_troop_mercenary_contract_end_date),
                    (call_script, "script_get_current_day"),
                    (assign, ":current_day", reg0),
                    (gt, ":current_day", ":last_date"),

                    (assign, ":left", 0),
                    (try_begin),
                        (store_troop_faction, ":faction", ":lord_no"),
                        (call_script, "script_cf_faction_needs_mercenaries", ":faction"),
                        # We leave a chance to end mercenary contract
                        (store_random_in_range, ":rand", 0, 10),
                        (gt, ":rand", 0),

                        (call_script, "script_get_current_day"),
                        (assign, ":end_date", reg0),
                        (val_add, ":end_date", 365*3),
                        (troop_set_slot, ":lord_no", slot_troop_mercenary_contract_end_date, ":end_date"),
                    (else_try),
                        (call_script, "script_troop_end_mercenary", ":lord_no"),
                        (assign, ":left", 1),
                    (try_end),

                    (eq, ":left", 1),
                (else_try),
                    (is_between, ":occupation", tko_kingdom_hero, tko_mercenary + 1),
                    (troop_get_slot, ":leaded_party", ":lord_no", slot_troop_leaded_party),
                    (gt, ":leaded_party", 0),
                    (party_is_active, ":leaded_party"),
                    (call_script, "script_party_process_mission", ":leaded_party", 0),
                (try_end),
            (try_end),
        ]),
    
    (weekly*2,
        [
            (try_for_range, ":lord_no", lords_begin, lords_end),
                (troop_get_slot, ":occupation", ":lord_no", slot_troop_kingdom_occupation),
                (troop_get_slot, ":prisoner_of", ":lord_no", slot_troop_prisoner_of),
                (try_begin),
                    (le, ":prisoner_of", 0), # Do not process prisoners
                    (try_begin),
                        (is_between, ":occupation", tko_kingdom_hero, tko_mercenary + 1),
                        (troop_get_slot, ":leaded_party", ":lord_no", slot_troop_leaded_party),
                        (troop_get_slot, ":garrisoned", ":lord_no", slot_troop_garrisoned),
                        (try_begin),
                            (gt, ":leaded_party", 0),
                        (else_try),
                            (is_between, ":garrisoned", centers_begin, centers_end),
                            (try_begin),
                                (call_script, "script_cf_lord_can_create_party", ":lord_no"),
                                (call_script, "script_create_lord_party", ":lord_no", ":garrisoned", 1),
                                (assign, ":party", reg0),
                                (call_script, "script_party_process_mission", ":party", 1),
                            (try_end),
                        (else_try),
                            (call_script, "script_cf_lord_can_spawn", ":lord_no"),
                            (call_script, "script_spawn_lord", ":lord_no"),
                        (try_end),
                        
                        (troop_get_slot, ":lord_level", ":lord_no", slot_troop_level),
                        (troop_get_slot, ":real_rank", ":lord_no", slot_troop_rank),
                        (troop_get_slot, ":equipment_level", ":lord_no", slot_troop_equipement_level),
                        (call_script, "script_troop_get_equipement_level", ":lord_no"),
                        (assign, ":best_equipment_rank", reg0),
                        (try_begin),
                            (neq, ":lord_level", ":real_rank"),
                            (call_script, "script_troop_update_level", ":lord_no", ":lord_level", ":real_rank"),
                        (else_try),
                            (neq, ":equipment_level", ":best_equipment_rank"),
                            (call_script, "script_troop_update_equipment_level", ":lord_no"),
                        (try_end),
                        
                        (try_begin),
                            (ge, ":real_rank", rank_two_village),

                            (call_script, "script_cf_troop_process_surplus_center", ":lord_no"),
                        (try_end),
                        
                        # Decrease days until next rethink for following marshall
                        (troop_get_slot, ":days_left", ":lord_no", slot_troop_days_next_rethink),
                        (val_sub, ":days_left", 1),
                        (val_max, ":days_left", 0),
                        (troop_set_slot, ":lord_no", slot_troop_days_next_rethink, ":days_left"),
                    (else_try),
                        (eq, ":occupation", tko_neutral_hero),
                        (troop_get_slot, ":leaded_party", ":lord_no", slot_troop_leaded_party),
                        (try_begin),
                            (gt, ":leaded_party", 0),
                        (else_try),
                            (troop_get_slot, ":home", ":lord_no", slot_troop_home),
                            (call_script, "script_create_lord_party", ":lord_no", ":home", 0),
                            (assign, ":party", reg0),
                            (party_set_slot, ":party", slot_party_type, spt_traveller),
                        (try_end),
                    (else_try),
                        (eq, ":occupation", tko_wanderer),
                        (troop_get_slot, ":leaded_party", ":lord_no", slot_troop_leaded_party),
                        (try_begin),
                            (gt, ":leaded_party", 0),
                        (else_try),
                            (troop_get_slot, ":home", ":lord_no", slot_troop_home),
                            (call_script, "script_create_lord_party", ":lord_no", ":home", 0),
                            (assign, ":party", reg0),
                            (party_set_slot, ":party", slot_party_type, spt_wanderer),
                        (try_end),
                    (try_end),
                (else_try),
                    # Try to free lord
                    # Very low chance if at war (escape)
                    # Highly likely if good relations (npc or faction)
                    # Increased chance if long time since prisoner
                    (call_script, "script_troop_prisoner", ":lord_no"),
                (try_end),
            (try_end),
        ]),

    (yearly, # Yearly wages for parties
        [
            (try_for_range, ":lord", lords_begin, lords_end),
                (troop_get_slot, ":occupation", ":lord", slot_troop_kingdom_occupation),
                (try_begin),
                    (is_between, ":occupation", tko_kingdom_hero, tko_mercenary + 1),

                    (troop_get_slot, ":real_debt", ":lord", slot_troop_budget_debt),
                    (troop_get_slot, ":perceived_debt", ":lord", slot_troop_budget_perceived_debt),
                    (val_mul, ":perceived_debt", 9),
                    (val_add, ":perceived_debt", ":real_debt"),
                    (val_div, ":perceived_debt", 10),
                    (troop_set_slot, ":lord", slot_troop_budget_perceived_debt, ":perceived_debt"),

                    (call_script, "script_troop_process_ideal_party_wages", ":lord"),

                    (try_begin),
                        (eq, ":occupation", tko_mercenary),
                        (call_script, "script_apply_mercenary_contract", ":lord"),
                    (try_end),
                (try_end),
                (try_begin),
                    (gt, ":occupation", tko_none),
                    (call_script, "script_troop_update_attitude", ":lord"),
                (try_end),
            (try_end),
            (try_for_range, ":center", centers_begin, centers_end),
                (call_script, "script_party_process_ideal_party_wages", ":center"),

                (call_script, "script_party_process_buildings_maintenance", ":center"),

                (try_begin),
                    (call_script, "script_cf_party_has_building", ":center", "itm_building_bank"),
                    (call_script, "script_party_get_building_efficiency", ":center", "itm_building_bank"),
                    (assign, ":efficiency", reg0),

                    (call_script, "script_party_get_bank_interests", ":center", bank_max_interests_base),
                    (store_div, ":bonus", reg0, 4),
                    (val_mul, ":bonus", ":efficiency"),
                    (val_div, ":bonus", 100),
                    (call_script, "script_party_add_accumulated_taxes", ":center", ":bonus", tax_type_bank_investments),
                (try_end),
            (try_end),

            (try_for_parties, ":party_no"),
                (neq, ":party_no", "$g_player_party"),
                # Every party must pay wages
                (call_script, "script_party_process_debts", ":party_no"),
                (call_script, "script_party_pay_debts", ":party_no"),
                (call_script, "script_party_pay_wages", ":party_no", -1),
                (call_script, "script_party_unpaid_wages_penalties", ":party_no"),
            (try_end),

            (try_begin),
                (troop_slot_eq, "$g_player_troop", slot_troop_kingdom_occupation, tko_mercenary),
                (call_script, "script_apply_mercenary_contract", "$g_player_troop"),
            (try_end),

            (call_script, "script_party_process_debts", "$g_player_party"),
            # For player we call the budget menu
            (assign, "$g_process_effects", 1),
            (start_presentation, "prsnt_budget_report"),
        ]),
    
    (yearly, # Weapon proficiency decay
        [
            (try_begin),
                # Might do it for all heroes
                # But will need to have them increase their proficiency after every battle
                # Or do it only to player companions at a reduced rate
                (call_script, "script_troop_proficiency_decay", "$g_player_troop"),
            (try_end),
        ]),
    
    (daily*2, # AI processing
        [
            (try_for_range, ":lord_no", lords_begin, lords_end),
                (troop_get_slot, ":occupation", ":lord_no", slot_troop_kingdom_occupation),
                (try_begin),
                    (is_between, ":occupation", tko_kingdom_hero, tko_mercenary + 1),
                    (troop_get_slot, ":leaded_party", ":lord_no", slot_troop_leaded_party),
                    (gt, ":leaded_party", 0),
                    (party_is_active, ":leaded_party"),
                    (call_script, "script_party_process_ai", ":leaded_party"),
                (try_end),
            (try_end),
        ]),
    
    (monthly*5/(kingdoms_end - kingdoms_begin), # Faction politics processing
        [
            (try_begin),
                (neg|is_between, "$g_politics_cur_faction", kingdoms_begin, kingdoms_end),
                (assign, "$g_politics_cur_faction", kingdoms_begin),

                (try_for_range, ":faction_no", kingdoms_begin, kingdoms_end),
                    (call_script, "script_reset_faction_politics", ":faction_no"),
                (try_end),
            (try_end),
            (try_begin),
                (call_script, "script_cf_debug", debug_faction|debug_simple),
                (str_store_faction_name, s10, "$g_politics_cur_faction"),
                (display_message, "@Current faction politics: {s10}"),
            (try_end),
            
            (call_script, "script_faction_process_politics", "$g_politics_cur_faction"),
            
            (val_add, "$g_politics_cur_faction", 1),
        ]),
    
    (monthly*2, # Free center processing
        [
            (try_for_range_backwards, ":cur_center", centers_begin, centers_end),
                (party_get_slot, ":lord", ":cur_center", slot_party_lord),
                (lt, ":lord", 0),
                (party_get_slot, ":center_faction", ":cur_center", slot_party_faction),
                (faction_set_slot, ":center_faction", slot_faction_current_free_center, ":cur_center"),
            (try_end),
        ]),

    (monthly, # Process kingdom distance
        [
            (try_for_range, ":cur_kingdom", kingdoms_begin, kingdoms_end),
                (try_for_range, ":slot", slot_faction_kingdom_distance_begin, slot_faction_kingdom_distance_end),
                    (faction_set_slot, ":cur_kingdom", ":slot", 9999),
                (try_end),
            (try_end),
            (try_for_range, ":center", walled_centers_begin, walled_centers_end),
                (try_for_range, ":other_center", walled_centers_begin, walled_centers_end),
                    (neq, ":center", ":other_center"),
                    (party_get_slot, ":center_faction", ":center", slot_party_faction),
                    (party_get_slot, ":other_center_faction", ":other_center", slot_party_faction),
                    (neq, ":center_faction", ":other_center_faction"),

                    (store_sub, ":offset", ":other_center_faction", kingdoms_begin),
                    (store_add, ":slot", ":offset", slot_faction_kingdom_distance_begin),
                    (faction_get_slot, ":min_distance", ":center_faction", ":slot"),
                    (store_distance_to_party_from_party, ":distance", ":center", ":other_center"),

                    (lt, ":distance", ":min_distance"),
                    (faction_set_slot, ":center_faction", ":slot", ":distance"),
                (try_end),
            (try_end),
        ]),

    (weekly, # Process kingdom strength
        [
            (try_for_range, ":cur_kingdom", kingdoms_begin, kingdoms_end),
                (faction_set_slot, ":cur_kingdom", slot_faction_strength_active, 0),
                (faction_set_slot, ":cur_kingdom", slot_faction_strength_ready, 0),
                (faction_set_slot, ":cur_kingdom", slot_faction_num_vassals, 0),
                (faction_set_slot, ":cur_kingdom", slot_faction_num_vassals_active, 0),
            (try_end),

            (try_begin),
                (store_faction_of_party, ":player_faction", "$g_player_party"),
                (is_between, ":player_faction", kingdoms_begin, kingdoms_end),

                (faction_get_slot, ":num_vassals", ":player_faction", slot_faction_num_vassals),
                (val_add, ":num_vassals", 1),
                (faction_set_slot, ":player_faction", slot_faction_num_vassals, ":num_vassals"),

                (faction_get_slot, ":num_vassals", ":player_faction", slot_faction_num_vassals_active),
                (val_add, ":num_vassals", 1),
                (faction_set_slot, ":player_faction", slot_faction_num_vassals_active, ":num_vassals"),

                (faction_get_slot, ":current_strength", ":player_faction", slot_faction_strength_active),
                (party_get_slot, ":value", "$g_player_party", slot_party_wages_cache),
                (val_add, ":current_strength", ":value"),
                (faction_set_slot, ":player_faction", slot_faction_strength_active, ":current_strength"),

                (faction_get_slot, ":current_strength", ":player_faction", slot_faction_strength_ready),
                (party_get_slot, ":value", "$g_player_party", slot_party_wages_cache),
                (val_add, ":current_strength", ":value"),
                (faction_set_slot, ":player_faction", slot_faction_strength_ready, ":current_strength"),
            (try_end),

            (try_for_range, ":lord_no", lords_begin, lords_end),
                (troop_get_slot, ":occupation", ":lord_no", slot_troop_kingdom_occupation),
                (try_begin),
                    # (this_or_next|eq, ":occupation", tko_),
                    (is_between, ":occupation", tko_kingdom_hero, tko_mercenary + 1),

                    (store_troop_faction, ":lord_kingdom", ":lord_no"),

                    (try_begin),
                        (eq, ":occupation", tko_kingdom_hero),
                        (faction_get_slot, ":num_vassals", ":lord_kingdom", slot_faction_num_vassals),
                        (val_add, ":num_vassals", 1),
                        (faction_set_slot, ":lord_kingdom", slot_faction_num_vassals, ":num_vassals"),
                    (else_try),
                        (eq, ":occupation", tko_mercenary),
                        (faction_get_slot, ":num_mercenaries", ":lord_kingdom", slot_faction_num_mercenaries),
                        (val_add, ":num_mercenaries", 1),
                        (faction_set_slot, ":lord_kingdom", slot_faction_num_mercenaries, ":num_mercenaries"),
                    (try_end),

                    (try_begin),
                        (troop_get_slot, ":leaded_party", ":lord_no", slot_troop_leaded_party),
                        (gt, ":leaded_party", 0),
                        (party_is_active, ":leaded_party"),

                        (faction_get_slot, ":num_vassals", ":lord_kingdom", slot_faction_num_vassals_active),
                        (val_add, ":num_vassals", 1),
                        (faction_set_slot, ":lord_kingdom", slot_faction_num_vassals_active, ":num_vassals"),

                        (faction_get_slot, ":current_strength", ":lord_kingdom", slot_faction_strength_active),
                        (party_get_slot, ":value", ":leaded_party", slot_party_wages_cache),
                        (val_add, ":current_strength", ":value"),
                        (faction_set_slot, ":lord_kingdom", slot_faction_strength_active, ":current_strength"),

                        (try_begin),
                            (party_get_slot, ":readiness", ":leaded_party", slot_party_readiness),
                            (eq, ":readiness", sfsr_ready),
                            (faction_get_slot, ":current_strength_ready", ":lord_kingdom", slot_faction_strength_ready),
                            (val_add, ":current_strength_ready", ":value"),
                            (faction_set_slot, ":lord_kingdom", slot_faction_strength_ready, ":current_strength_ready"),
                        (try_end),
                    (try_end),
                (try_end),
            (try_end),

            (try_for_range, ":center_no", walled_centers_begin, walled_centers_end),
                (store_faction_of_party, ":faction_no", ":center_no"),
                (faction_get_slot, ":current_strength", ":faction_no", slot_faction_strength_active),
                (party_get_slot, ":value", ":center_no", slot_party_wages_cache),
                (val_add, ":current_strength", ":value"),
                (faction_set_slot, ":faction_no", slot_faction_strength_active, ":current_strength"),
            (try_end),

            (try_for_range, ":war_storage", war_storages_begin, war_storages_end),
                (faction_set_slot, ":war_storage", slot_war_defender_strength, 0),
                (faction_set_slot, ":war_storage", slot_war_attacker_strength, 0),
            (try_end),

            (try_for_range, ":war_storage", war_storages_begin, war_storages_end),
                (faction_slot_eq, ":war_storage", slot_war_active, 1),

                (faction_get_slot, ":defender_strength", ":war_storage", slot_war_defender_strength),
                (faction_get_slot, ":attacker_strength", ":war_storage", slot_war_attacker_strength),

                (try_for_range, ":participant", slot_war_kingdom_participant_begin, slot_war_kingdom_participant_end),
                    (neq, ":participant", swkp_bystander),
                    (store_sub, ":offset", ":participant", slot_war_kingdom_participant_begin),
                    (store_add, ":faction", ":offset", kingdoms_begin),
                    (faction_get_slot, ":faction_strength", ":faction", slot_faction_strength_active),

                    (try_begin),
                        (lt, ":participant", swkp_bystander), # defender
                        (val_add, ":defender_strength", ":faction_strength"),
                    (else_try),
                        (gt, ":participant", swkp_bystander), # attacker
                        (val_add, ":attacker_strength", ":faction_strength"),
                    (try_end),
                (try_end),

                (faction_set_slot, ":war_storage", slot_war_defender_strength, ":defender_strength"),
                (faction_set_slot, ":war_storage", slot_war_attacker_strength, ":attacker_strength"),
            (try_end),
        ]),

    (yearly, # Neutral heroes population
        [
            (assign, ":num_heroes", 0),
            (try_for_range, ":npc", npc_heroes_begin, npc_heroes_end),
                (troop_slot_eq, ":npc", slot_troop_kingdom_occupation, tko_neutral_hero),
                (val_add, ":num_heroes", 1),
            (try_end),

            (try_begin),
                (lt, ":num_heroes", 12),
                (call_script, "script_find_free_lord"),
                (assign, ":npc", reg0),
                (call_script, "script_ready_npc", ":npc", -1, tko_neutral_hero, 1),
            (try_end),

            (assign, ":num_heroes", 0),
            (try_for_range, ":npc", npc_heroes_begin, npc_heroes_end),
                (troop_slot_eq, ":npc", slot_troop_kingdom_occupation, tko_wanderer),
                (val_add, ":num_heroes", 1),
            (try_end),

            (try_begin),
                (lt, ":num_heroes", 20),
                (call_script, "script_find_free_lord"),
                (assign, ":npc", reg0),
                (call_script, "script_ready_npc", ":npc", -1, tko_wanderer, 1),
            (try_end),
        ]),

    (yearly,
        [
            # Reserved heroes cleanup
            (try_for_range, ":npc", npc_heroes_begin, npc_heroes_end),
                (troop_slot_eq, ":npc", slot_troop_kingdom_occupation, tko_reserved),
                (call_script, "script_troop_get_age", ":npc"),
                (assign, ":age", reg0),

                (gt, ":age", 60),
                # Retire old notables
                (try_begin),
                    (call_script, "script_cf_debug", debug_simple),
                    (str_store_troop_name, s10, ":npc"),
                    (assign, reg10, ":age"),
                    (display_message, "@Retiring old reserved {s10} at age {reg10}"),
                (try_end),
                (call_script, "script_init_lord", ":npc"),
            (try_end),
            # Claims cleanup

            (call_script, "script_get_current_day"),
            (assign, ":current_day", reg0),
            (try_for_range, ":index", 0, claims_count_max),
                (store_mul, ":offset", ":index", claims_slot_count),
                (val_add, ":offset", slot_claim_source_begin),
                (store_add, ":expiration_slot", ":offset", 5),
                (faction_get_slot, ":expiration", "fac_claims_storage", ":expiration_slot"),

                (neq, ":expiration", -1),
                (gt, ":current_day", ":expiration"),
                (call_script, "script_claim_remove", ":index"),
            (try_end),

        ]),

    (weekly, # Centers corruption
        [
            (call_script, "script_get_current_day"),
            (assign, ":current_day", reg0),
            (try_for_range, ":cur_center", centers_begin, centers_end),
                (party_get_slot, ":current_corruption", ":cur_center", slot_party_corruption),
                (party_get_slot, ":last_visit", ":cur_center", slot_party_last_owner_visit),

                (party_get_slot, ":leader", ":cur_center", slot_party_lord),
                (store_sub, ":diff", ":current_day", ":last_visit"),
                (try_begin),
                    (ge, ":leader", 0),
                    (call_script, "script_cf_troop_is_in_center", ":leader", ":cur_center"),
                    (val_sub, ":current_corruption", 5),
                    (val_max, ":current_corruption", 0),
                (else_try),
                    (gt, ":diff", 14),
                    (val_add, ":current_corruption", 1),
                    (val_min, ":current_corruption", 100),
                (else_try),
                    (le, ":diff", 7),
                    (val_sub, ":current_corruption", 1),
                    (val_max, ":current_corruption", 0),
                (try_end),
                (party_set_slot, ":cur_center", slot_party_corruption, ":current_corruption"),
            (try_end),  
        ]),

    (monthly,
        [
            (assign, ":has_joined_player", 0),
            (try_for_range, ":npc", npc_heroes_begin, npc_heroes_end),
                (troop_get_slot, ":occupation", ":npc", slot_troop_kingdom_occupation),
                (eq, ":occupation", tko_follower),

                (troop_get_slot, ":companion_of", ":npc", slot_troop_companion_of),
                (this_or_next|eq, ":companion_of", "$g_player_troop"),
                (is_between, ":companion_of", npc_heroes_begin, npc_heroes_end),

                (try_begin),
                    (call_script, "script_cf_debug", debug_ai),
                    (str_store_troop_name, s10, ":npc"),
                    (str_store_troop_name, s11, ":companion_of"),
                    (display_message, "@{s10} is companion of {s11}"),
                (try_end),

                (troop_get_slot, ":prisoner_of", ":npc", slot_troop_prisoner_of),
                (le, ":prisoner_of", -1),
                (try_begin),
                    (call_script, "script_cf_debug", debug_ai),
                    (display_message, "@{s10} not a prisoner"),
                (try_end),

                (assign, ":continue", 0),
                (try_begin),
                    (eq, ":companion_of", "$g_player_troop"),

                    (try_begin),
                        (call_script, "script_cf_debug", debug_ai),
                        (display_message, "@{s10} leader is player"),
                    (try_end),
                    (troop_get_slot, ":prisoner_of", ":npc", slot_troop_prisoner_of),
                    (troop_get_slot, ":player_prisoner", "$g_player_troop", slot_troop_prisoner_of),
                    (eq, ":player_prisoner", -1),
                    (try_begin),
                        (call_script, "script_cf_debug", debug_ai),
                        (display_message, "@{s10} leader is not prisoner"),
                    (try_end),
                    (assign, ":continue", 1),
                (else_try),
                    (troop_get_slot, ":leader_party", ":companion_of", slot_troop_leaded_party),
                    (ge, ":leader_party", 0),
                    (try_begin),
                        (call_script, "script_cf_debug", debug_ai),
                        (display_message, "@{s10} leader has a party"),
                    (try_end),
                    (party_is_active, ":leader_party"),

                    (try_begin),
                        (call_script, "script_cf_debug", debug_ai),
                        (display_message, "@{s10} leader's party is active"),
                    (try_end),
                    (assign, ":continue", 1),
                (try_end),
                (eq, ":continue", 1),

                (party_get_num_companion_stacks, ":num_stacks", ":leader_party"),
                (assign, ":has_companion", 0),
                (try_for_range, ":cur_stack", 0, ":num_stacks"),
                    (party_stack_get_troop_id, ":troop_id", ":leader_party", ":cur_stack"),
                    (eq, ":troop_id", ":npc"),
                    (assign, ":has_companion", 1),
                    (assign, ":num_stacks", 0),
                (try_end),

                (eq, ":has_companion", 0),
                (try_begin),
                    (call_script, "script_cf_debug", debug_ai),
                    (display_message, "@{s10} is not in leader's party"),
                (try_end),
                (try_begin),
                    (eq, ":companion_of", "$g_player_troop"),
                    (try_begin),
                        (call_script, "script_cf_debug", debug_ai),
                        (display_message, "@{s10} is starting meeting"),
                    (try_end),
                    (eq, ":has_joined_player", 0),
                    (assign, "$temp", ":npc"),
                    (jump_to_menu, "mnu_encounter_talk"),
                    (assign, ":has_joined_player", 1),
                (else_try),
                    (party_add_members, ":leader_party", ":npc", 1),
                (try_end),
            (try_end),
        ]),


    (yearly*5,
        [
            (try_for_range, ":faction_no", kingdoms_begin, kingdoms_end),
            # Reduce threat
                (faction_get_slot, ":threat", ":faction_no", slot_faction_threat),
                (try_begin),
                    (gt, ":threat", 0),
                    (val_sub, ":threat", 1),
                    (faction_set_slot, ":faction_no", slot_faction_threat, ":threat"),
                    (try_begin),
                        (call_script, "script_cf_debug", debug_war|debug_current),
                        (str_store_faction_name, s10, ":faction_no"),
                        (assign, reg10, ":threat"),
                        (display_message, "@{s10} threat reduced to {reg10}"),
                    (try_end),
                (try_end),
            (try_end),
        ]),
]
