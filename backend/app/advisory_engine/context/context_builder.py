class AdvisoryContextBuilder:

    @staticmethod
    def build(
        farmer,
        weather,
        crop_stage
    ):

        return {

            "region": "Dharwad",

            "soil_type":
                farmer.soil_type.lower(),

            "crop_stage":
                crop_stage["current_stage"],

            "temperature":
                weather["temperature"],

            "humidity":
                weather["humidity"],

            "rainfall_mm":
                weather["rainfall_mm"],

            "wind_speed":
                weather["wind_speed"],

            "farm_size":
                farmer.farm_dim,

            "irrigation_type":
                farmer.irrigation_type.lower(),

            "water_source":
                farmer.water_source.lower(),

            "maize_variety":
                farmer.maize_var.lower()
        }