EVENTS = [
    # Positive
    {'name': 'Perfect Weather',      'msg': '  Perfect weather! Everyone hikes faster!  ',      'type': 'temp_global',  'mult': 1.5,  'duration': 30, 'good': True},
    {'name': 'Energy Surge',         'msg': '  Energy surge! Tap power doubled for 30s!  ',     'type': 'temp_tap',     'mult': 2.0,  'duration': 30, 'good': True},
    {'name': 'Wildlife Fans Arrive', 'msg': '  Wildlife fans join the hike! +25% for 45s!  ',   'type': 'temp_global',  'mult': 1.25, 'duration': 45, 'good': True},
    {'name': 'Trail Shortcut Found', 'msg': '  Shortcut found! Bonus steps!  ',                 'type': 'instant_prod', 'secs': 20,                   'good': True},
    {'name': 'Viral Hiking Post',    'msg': '  Trail went viral! Bonus hype!  ',                'type': 'instant_prod', 'secs': 15,                   'good': True},
    # Negative
    {'name': 'Thunderstorm',         'msg': '  Thunderstorm! Steps cut in half for 30s!  ',     'type': 'temp_global',  'mult': 0.5,  'duration': 30, 'good': False},
    {'name': 'Muddy Trail',          'msg': '  Muddy trail! Slow going for 30s!  ',             'type': 'temp_global',  'mult': 0.75, 'duration': 30, 'good': False},
    {'name': 'Sore Feet',            'msg': '  Sore feet! Tap power halved for 30s!  ',         'type': 'temp_tap',     'mult': 0.5,  'duration': 30, 'good': False},
    {'name': 'Trail Closed',         'msg': '  Trail closed ahead! Lost some progress!  ',      'type': 'instant_prod', 'secs': -10,                  'good': False},
    {'name': 'Bear Sighting',        'msg': '  Bear sighting! Team scattered for 20s!  ',       'type': 'temp_global',  'mult': 0.6,  'duration': 20, 'good': False},
]

GENERATORS = [
    {'name': 'Hiking Buddy',    'base_cost':         15, 'base_prod':     0.1},
    {'name': 'Trail Scout',     'base_cost':        100, 'base_prod':     0.5},
    {'name': 'Nature Guide',    'base_cost':      1_100, 'base_prod':     4.0},
    {'name': 'Park Ranger',     'base_cost':     12_000, 'base_prod':    20.0},
    {'name': 'Mountain Club',   'base_cost':    130_000, 'base_prod':   100.0},
    {'name': 'Expedition Team', 'base_cost':  1_400_000, 'base_prod':   400.0},
    {'name': 'Research Crew',   'base_cost': 20_000_000, 'base_prod':  2000.0},
    {'name': 'Summit Legend',   'base_cost':330_000_000, 'base_prod': 10000.0},
]

UPGRADES = [
    # --- Hiking Buddy ---
    {
        'name': 'Trail Snacks',
        'desc': 'Buddies hike 2x faster',
        'cost': 100,
        'unlock': {'type': 'gen_owned', 'gen': 0, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 0, 'mult': 2.0},
    },
    {
        'name': "Buddy's New Boots",
        'desc': 'Buddies hike 2x faster',
        'cost': 1_000,
        'unlock': {'type': 'gen_owned', 'gen': 0, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 0, 'mult': 2.0},
    },
    # --- Trail Scout ---
    {
        'name': 'Binoculars',
        'desc': 'Scouts spot 2x more shortcuts',
        'cost': 1_000,
        'unlock': {'type': 'gen_owned', 'gen': 1, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 1, 'mult': 2.0},
    },
    {
        'name': 'Shortcut Map',
        'desc': 'Scouts are 2x more efficient',
        'cost': 10_000,
        'unlock': {'type': 'gen_owned', 'gen': 1, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 1, 'mult': 2.0},
    },
    # --- Nature Guide ---
    {
        'name': 'Field Guide Book',
        'desc': 'Guides lead 2x better routes',
        'cost': 11_000,
        'unlock': {'type': 'gen_owned', 'gen': 2, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 2, 'mult': 2.0},
    },
    {
        'name': 'Expert Cert.',
        'desc': 'Guides are 2x more skilled',
        'cost': 110_000,
        'unlock': {'type': 'gen_owned', 'gen': 2, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 2, 'mult': 2.0},
    },
    # --- Park Ranger ---
    {
        'name': 'Ranger Radio',
        'desc': 'Rangers cover 2x more ground',
        'cost': 120_000,
        'unlock': {'type': 'gen_owned', 'gen': 3, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 3, 'mult': 2.0},
    },
    {
        'name': 'Park Vehicle',
        'desc': 'Rangers travel 2x faster',
        'cost': 1_200_000,
        'unlock': {'type': 'gen_owned', 'gen': 3, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 3, 'mult': 2.0},
    },
    # --- Mountain Club ---
    {
        'name': 'Club Newsletter',
        'desc': 'Club recruits 2x more walkers',
        'cost': 1_300_000,
        'unlock': {'type': 'gen_owned', 'gen': 4, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 4, 'mult': 2.0},
    },
    {
        'name': 'Annual Expedition',
        'desc': 'Club expeditions are 2x larger',
        'cost': 13_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 4, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 4, 'mult': 2.0},
    },
    # --- Expedition Team ---
    {
        'name': 'Pro Gear',
        'desc': 'Teams are 2x more effective',
        'cost': 14_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 5, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 5, 'mult': 2.0},
    },
    {
        'name': 'Sponsor Deal',
        'desc': 'Teams get 2x better funding',
        'cost': 140_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 5, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 5, 'mult': 2.0},
    },
    # --- Research Crew ---
    {
        'name': 'Research Grant',
        'desc': 'Crews map 2x more paths',
        'cost': 200_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 6, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 6, 'mult': 2.0},
    },
    {
        'name': 'Published Paper',
        'desc': 'Crews attract 2x more talent',
        'cost': 2_000_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 6, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 6, 'mult': 2.0},
    },
    # --- Summit Legend ---
    {
        'name': 'Legend Status',
        'desc': 'Legends inspire 2x more steps',
        'cost': 3_300_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 7, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 7, 'mult': 2.0},
    },
    {
        'name': 'Mythic Status',
        'desc': 'Legends become 2x more mythic',
        'cost': 33_000_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 7, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 7, 'mult': 2.0},
    },
    # --- Tap upgrades ---
    {
        'name': 'Better Shoes',
        'desc': 'Each tap earns 2x more steps',
        'cost': 50,
        'unlock': {'type': 'taps', 'amount': 10},
        'effect': {'type': 'tap_mult', 'mult': 2.0},
    },
    {
        'name': 'Walking Poles',
        'desc': 'Each tap earns 2x more steps',
        'cost': 2_000,
        'unlock': {'type': 'taps', 'amount': 100},
        'effect': {'type': 'tap_mult', 'mult': 2.0},
    },
    {
        'name': 'Turbo Stride',
        'desc': 'Each tap earns 2x more steps',
        'cost': 200_000,
        'unlock': {'type': 'taps', 'amount': 1_000},
        'effect': {'type': 'tap_mult', 'mult': 2.0},
    },
    # --- Global multipliers ---
    {
        'name': 'Trail Fever',
        'desc': 'Everyone hikes 1.5x faster',
        'cost': 500_000,
        'unlock': {'type': 'total_steps', 'amount': 100_000},
        'effect': {'type': 'global_mult', 'mult': 1.5},
    },
    {
        'name': 'Mountain Madness',
        'desc': 'All hikers 1.5x more energised',
        'cost': 500_000_000,
        'unlock': {'type': 'total_steps', 'amount': 50_000_000},
        'effect': {'type': 'global_mult', 'mult': 1.5},
    },
]

ACHIEVEMENTS = [
    # Step milestones
    {'name': 'First Steps',      'cond': {'type': 'total_steps', 'amount': 1_000}},
    {'name': 'Trail Starter',    'cond': {'type': 'total_steps', 'amount': 10_000}},
    {'name': 'Keen Hiker',       'cond': {'type': 'total_steps', 'amount': 100_000}},
    {'name': 'Trail Runner',     'cond': {'type': 'total_steps', 'amount': 1_000_000}},
    {'name': 'Marathon Hiker',   'cond': {'type': 'total_steps', 'amount': 10_000_000}},
    {'name': 'Century Hiker',    'cond': {'type': 'total_steps', 'amount': 100_000_000}},
    {'name': 'Billion Steps',    'cond': {'type': 'total_steps', 'amount': 1_000_000_000}},
    {'name': 'Beyond the Peak',  'cond': {'type': 'total_steps', 'amount': 10_000_000_000}},
    # Tap milestones
    {'name': 'Getting Moving',   'cond': {'type': 'taps', 'amount': 100}},
    {'name': 'Tap Happy',        'cond': {'type': 'taps', 'amount': 500}},
    {'name': 'Finger Workout',   'cond': {'type': 'taps', 'amount': 1_000}},
    {'name': 'Tap Legend',       'cond': {'type': 'taps', 'amount': 5_000}},
    # Generator milestones (any single generator reaching count)
    {'name': 'Got Company',      'cond': {'type': 'any_gen', 'amount': 1}},
    {'name': 'Growing Team',     'cond': {'type': 'any_gen', 'amount': 10}},
    {'name': 'Big Team',         'cond': {'type': 'any_gen', 'amount': 25}},
    {'name': 'Massive Crew',     'cond': {'type': 'any_gen', 'amount': 50}},
    {'name': 'Legendary Crew',   'cond': {'type': 'any_gen', 'amount': 100}},
    # Region unlocks
    {'name': 'Into the Hills',   'cond': {'type': 'region', 'index': 1}},
    {'name': 'Mountain Bound',   'cond': {'type': 'region', 'index': 2}},
    {'name': 'Summit Reached',   'cond': {'type': 'region', 'index': 3}},
]

REGIONS = [
    {
        'name': 'Forest Trail',
        'unlock_steps': 0,
        'scene': [
            "   *   *    *         *   *   *   ",
            "  /|\\  /|\\  /|\\      /|\\  /|\\  /|\\",
            "   |    |    |        |    |    |  ",
            "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~",
            "  -- PRESS [SPACE] TO HIKE --     ",
        ],
    },
    {
        'name': 'Rolling Hills',
        'unlock_steps': 500_000,
        'scene': [
            "           _           _          ",
            "          / \\    _   / \\   _     ",
            "         /   \\  / \\ /   \\ / \\   ",
            "~~~~~~~~/ hills \\~/ and hills \\~~",
            "  -- PRESS [SPACE] TO HIKE --     ",
        ],
    },
    {
        'name': 'Mountain Pass',
        'unlock_steps': 50_000_000,
        'scene': [
            "         /\\          /\\           ",
            "        /  \\    /\\  /  \\         ",
            "       /    \\  /  \\/    \\        ",
            "~~~~~~/ pass \\/ mountains \\~~~~~~",
            "  -- PRESS [SPACE] TO HIKE --     ",
        ],
    },
    {
        'name': 'The Summit',
        'unlock_steps': 5_000_000_000,
        'scene': [
            "              *                   ",
            "             /|\\                  ",
            "            / | \\   YOU MADE IT! ",
            "~~~~~~~~~~~/ SUMMIT \\~~~~~~~~~~~~~",
            "  -- PRESS [SPACE] TO HIKE --     ",
        ],
    },
]
