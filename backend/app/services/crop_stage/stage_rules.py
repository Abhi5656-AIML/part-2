MAIZE_STAGE_RULES = [

    {
        "stage": "Germination",
        "min_gdd": 0,
        "max_gdd": 100,
        "recommendation":
            "Maintain light soil moisture."
    },

    {
        "stage": "Emergence",
        "min_gdd": 100,
        "max_gdd": 180,
        "recommendation":
            "Monitor seedling health."
    },

    {
        "stage": "Vegetative",
        "min_gdd": 180,
        "max_gdd": 450,
        "recommendation":
            "Nitrogen application critical."
    },

    {
        "stage": "Knee High",
        "min_gdd": 450,
        "max_gdd": 700,
        "recommendation":
            "Ensure sufficient irrigation."
    },

    {
        "stage": "Tasseling",
        "min_gdd": 700,
        "max_gdd": 900,
        "recommendation":
            "Water stress must be avoided."
    },

    {
        "stage": "Silking",
        "min_gdd": 900,
        "max_gdd": 1050,
        "recommendation":
            "Critical reproductive stage."
    },

    {
        "stage": "Grain Filling",
        "min_gdd": 1050,
        "max_gdd": 1300,
        "recommendation":
            "Balanced irrigation required."
    },

    {
        "stage": "Maturity",
        "min_gdd": 1300,
        "max_gdd": 99999,
        "recommendation":
            "Prepare for harvest."
    }

]