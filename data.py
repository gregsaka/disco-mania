EVENTS = [
    # Positive
    {'name': 'DJ Drops the Beat',       'msg': '  DJ drops a banger! Everyone grooves faster!  ',    'type': 'temp_global',  'mult': 1.5,  'duration': 30, 'good': True},
    {'name': 'Energy Drink Rush',        'msg': '  Energy drink rush! Dance power doubled for 30s!  ','type': 'temp_tap',     'mult': 2.0,  'duration': 30, 'good': True},
    {'name': 'Flash Mob Joins In',       'msg': '  Flash mob joins in! +25% groove for 45s!  ',       'type': 'temp_global',  'mult': 1.25, 'duration': 45, 'good': True},
    {'name': 'Killer Remix Dropped',     'msg': '  Killer remix dropped! Bonus moves!  ',             'type': 'instant_prod', 'secs': 20,                   'good': True},
    {'name': 'Went Viral Online',        'msg': '  Your moves went viral! Bonus groove!  ',           'type': 'instant_prod', 'secs': 15,                   'good': True},
    # Negative
    {'name': 'Sound System Cuts Out',    'msg': '  Sound system cuts out! Half groove for 30s!  ',    'type': 'temp_global',  'mult': 0.5,  'duration': 30, 'good': False},
    {'name': 'Sticky Dance Floor',       'msg': '  Sticky dance floor! Slow moves for 30s!  ',        'type': 'temp_global',  'mult': 0.75, 'duration': 30, 'good': False},
    {'name': 'Twisted Ankle',            'msg': '  Twisted ankle! Dance power halved for 30s!  ',     'type': 'temp_tap',     'mult': 0.5,  'duration': 30, 'good': False},
    {'name': 'Venue Temporarily Closed', 'msg': '  Venue closed briefly! Lost some progress!  ',      'type': 'instant_prod', 'secs': -10,                  'good': False},
    {'name': 'VIP Clears the Floor',     'msg': '  VIP clears the floor! Scattered for 20s!  ',       'type': 'temp_global',  'mult': 0.6,  'duration': 20, 'good': False},
]

GENERATORS = [
    {'name': 'Solo Dancer',   'base_cost':         15, 'base_prod':     0.1},
    {'name': 'Dance Partner', 'base_cost':        100, 'base_prod':     0.5},
    {'name': 'Backup Dancer', 'base_cost':      1_100, 'base_prod':     4.0},
    {'name': 'Choreographer', 'base_cost':     12_000, 'base_prod':    20.0},
    {'name': 'Dance Crew',    'base_cost':    130_000, 'base_prod':   100.0},
    {'name': 'Dance Troupe',  'base_cost':  1_400_000, 'base_prod':   400.0},
    {'name': 'Dance Academy', 'base_cost': 20_000_000, 'base_prod':  2000.0},
    {'name': 'Disco Legend',  'base_cost':330_000_000, 'base_prod': 10000.0},
]

UPGRADES = [
    # --- Solo Dancer ---
    {
        'name': 'Mirror Ball',
        'desc': 'Dancers groove 2x harder',
        'cost': 100,
        'unlock': {'type': 'gen_owned', 'gen': 0, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 0, 'mult': 2.0},
    },
    {
        'name': 'Disco Shoes',
        'desc': 'Dancers move 2x faster',
        'cost': 1_000,
        'unlock': {'type': 'gen_owned', 'gen': 0, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 0, 'mult': 2.0},
    },
    # --- Dance Partner ---
    {
        'name': 'Laser Lights',
        'desc': 'Partners spot the beat 2x better',
        'cost': 1_000,
        'unlock': {'type': 'gen_owned', 'gen': 1, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 1, 'mult': 2.0},
    },
    {
        'name': 'Rhythm Chart',
        'desc': 'Partners are 2x more in sync',
        'cost': 10_000,
        'unlock': {'type': 'gen_owned', 'gen': 1, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 1, 'mult': 2.0},
    },
    # --- Backup Dancer ---
    {
        'name': 'Dance Manual',
        'desc': 'Backups learn 2x faster',
        'cost': 11_000,
        'unlock': {'type': 'gen_owned', 'gen': 2, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 2, 'mult': 2.0},
    },
    {
        'name': 'Pro Certification',
        'desc': 'Backups are 2x more skilled',
        'cost': 110_000,
        'unlock': {'type': 'gen_owned', 'gen': 2, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 2, 'mult': 2.0},
    },
    # --- Choreographer ---
    {
        'name': 'Stage Monitor',
        'desc': 'Choreographers hear 2x better',
        'cost': 120_000,
        'unlock': {'type': 'gen_owned', 'gen': 3, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 3, 'mult': 2.0},
    },
    {
        'name': 'Tour Bus',
        'desc': 'Choreographers travel 2x faster',
        'cost': 1_200_000,
        'unlock': {'type': 'gen_owned', 'gen': 3, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 3, 'mult': 2.0},
    },
    # --- Dance Crew ---
    {
        'name': 'Social Media Buzz',
        'desc': 'Crew recruits 2x more dancers',
        'cost': 1_300_000,
        'unlock': {'type': 'gen_owned', 'gen': 4, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 4, 'mult': 2.0},
    },
    {
        'name': 'World Tour',
        'desc': 'Crew shows are 2x larger',
        'cost': 13_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 4, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 4, 'mult': 2.0},
    },
    # --- Dance Troupe ---
    {
        'name': 'Pro Equipment',
        'desc': 'Troupes are 2x more effective',
        'cost': 14_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 5, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 5, 'mult': 2.0},
    },
    {
        'name': 'Record Label Deal',
        'desc': 'Troupes get 2x better funding',
        'cost': 140_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 5, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 5, 'mult': 2.0},
    },
    # --- Dance Academy ---
    {
        'name': 'Dance Scholarship',
        'desc': 'Academy trains 2x more styles',
        'cost': 200_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 6, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 6, 'mult': 2.0},
    },
    {
        'name': 'Viral Video',
        'desc': 'Academy attracts 2x more talent',
        'cost': 2_000_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 6, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 6, 'mult': 2.0},
    },
    # --- Disco Legend ---
    {
        'name': 'Icon Status',
        'desc': 'Legends inspire 2x more moves',
        'cost': 3_300_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 7, 'amount': 1},
        'effect': {'type': 'gen_mult', 'gen': 7, 'mult': 2.0},
    },
    {
        'name': 'Immortal Status',
        'desc': 'Legends become 2x more iconic',
        'cost': 33_000_000_000,
        'unlock': {'type': 'gen_owned', 'gen': 7, 'amount': 10},
        'effect': {'type': 'gen_mult', 'gen': 7, 'mult': 2.0},
    },
    # --- Dance upgrades ---
    {
        'name': 'New Dance Shoes',
        'desc': 'Each dance earns 2x more moves',
        'cost': 50,
        'unlock': {'type': 'taps', 'amount': 10},
        'effect': {'type': 'tap_mult', 'mult': 2.0},
    },
    {
        'name': 'Glow Sticks',
        'desc': 'Each dance earns 2x more moves',
        'cost': 2_000,
        'unlock': {'type': 'taps', 'amount': 100},
        'effect': {'type': 'tap_mult', 'mult': 2.0},
    },
    {
        'name': 'Turbo Groove',
        'desc': 'Each dance earns 2x more moves',
        'cost': 200_000,
        'unlock': {'type': 'taps', 'amount': 1_000},
        'effect': {'type': 'tap_mult', 'mult': 2.0},
    },
    # --- Global multipliers ---
    {
        'name': 'Disco Fever',
        'desc': 'Everyone grooves 1.5x harder',
        'cost': 500_000,
        'unlock': {'type': 'total_steps', 'amount': 100_000},
        'effect': {'type': 'global_mult', 'mult': 1.5},
    },
    {
        'name': 'Dance Madness',
        'desc': 'All dancers 1.5x more energised',
        'cost': 500_000_000,
        'unlock': {'type': 'total_steps', 'amount': 50_000_000},
        'effect': {'type': 'global_mult', 'mult': 1.5},
    },
]

ACHIEVEMENTS = [
    # Move milestones
    {'name': 'First Moves',          'cond': {'type': 'total_steps', 'amount': 1_000}},
    {'name': 'Floor Starter',        'cond': {'type': 'total_steps', 'amount': 10_000}},
    {'name': 'Keen Dancer',          'cond': {'type': 'total_steps', 'amount': 100_000}},
    {'name': 'Floor Runner',         'cond': {'type': 'total_steps', 'amount': 1_000_000}},
    {'name': 'Marathon Dancer',      'cond': {'type': 'total_steps', 'amount': 10_000_000}},
    {'name': 'Century Dancer',       'cond': {'type': 'total_steps', 'amount': 100_000_000}},
    {'name': 'Billion Moves',        'cond': {'type': 'total_steps', 'amount': 1_000_000_000}},
    {'name': 'Beyond the Spotlight', 'cond': {'type': 'total_steps', 'amount': 10_000_000_000}},
    # Dance milestones
    {'name': 'Getting Grooving',     'cond': {'type': 'taps', 'amount': 100}},
    {'name': 'Dance Happy',          'cond': {'type': 'taps', 'amount': 500}},
    {'name': 'Groove Workout',       'cond': {'type': 'taps', 'amount': 1_000}},
    {'name': 'Dance Legend',         'cond': {'type': 'taps', 'amount': 5_000}},
    # Crew milestones (any single dancer type reaching count)
    {'name': 'Found a Partner',      'cond': {'type': 'any_gen', 'amount': 1}},
    {'name': 'Growing Crew',         'cond': {'type': 'any_gen', 'amount': 10}},
    {'name': 'Big Crew',             'cond': {'type': 'any_gen', 'amount': 25}},
    {'name': 'Massive Dance Crew',   'cond': {'type': 'any_gen', 'amount': 50}},
    {'name': 'Legendary Dance Crew', 'cond': {'type': 'any_gen', 'amount': 100}},
    # Venue unlocks
    {'name': 'Hitting the Floor',    'cond': {'type': 'region', 'index': 1}},
    {'name': 'Club Bound',           'cond': {'type': 'region', 'index': 2}},
    {'name': 'Main Stage Reached',   'cond': {'type': 'region', 'index': 3}},
]

REGIONS = [
    {
        'name': 'Your Living Room',
        'unlock_steps': 0,
        'scene': [
            "                                  ",
            "           \\o/                    ",
            "            |    just you...      ",
            "========== DANCE FLOOR ===========",
            "  -- PRESS [SPACE] TO DANCE --    ",
        ],
    },
    {
        'name': 'Local Club',
        'unlock_steps': 500_000,
        'scene': [
            "    *       *       *       *     ",
            "   \\o/     \\o/     \\o/           ",
            "    |       |       |              ",
            "========== DANCE FLOOR ===========",
            "  -- PRESS [SPACE] TO DANCE --    ",
        ],
    },
    {
        'name': 'City Venue',
        'unlock_steps': 50_000_000,
        'scene': [
            "  * * * * * * * * * * * * * *    ",
            " \\o/\\o/ \\o/\\o/ \\o/\\o/ \\o/     ",
            "  |  |   |  |   |  |   |          ",
            "========== DANCE FLOOR ===========",
            "  -- PRESS [SPACE] TO DANCE --    ",
        ],
    },
    {
        'name': 'Main Stage',
        'unlock_steps': 5_000_000_000,
        'scene': [
            "  . * . * . * . * . * . * . *    ",
            " \\O/ \\O/ \\O/ \\O/ \\O/ \\O/ \\O/  ",
            "  |   |   |   |   |   |   |       ",
            "======== MAIN  STAGE  ============",
            "  -- PRESS [SPACE] TO DANCE --    ",
        ],
    },
]
