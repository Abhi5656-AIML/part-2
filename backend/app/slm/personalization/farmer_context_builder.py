class FarmerContextBuilder:

    @staticmethod
    def build(farmer):

        return f"""

Farmer Information:

Region: Dharwad

Soil Type:
{farmer.soil_type}

Irrigation Type:
{farmer.irrigation_type}

Farm Size:
{farmer.farm_dim} acres

Maize Variety:
{farmer.maize_var}

Water Source:
{farmer.water_source}

"""