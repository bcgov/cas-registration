from django.core.cache import cache
from django.db.models import QuerySet
from reporting.models import FuelType
from reporting.schema.fuel import FuelTypeSchema

##### GET #####


class FuelTypeDataAccessService:
    @classmethod
    def get_cache_key(cls) -> str:
        return cls.__name__

    @classmethod
    def get_fuels(cls) -> QuerySet[FuelType]:
        cached_data: QuerySet[FuelType] | None = cache.get(cls.get_cache_key())
        if cached_data:
            return cached_data
        else:
            fuels = FuelType.objects.only(*FuelTypeSchema.Meta.fields).order_by("name")
            cache.set(cls.get_cache_key(), fuels, 60 * 60 * 24 * 1)  # 1 day
            return fuels

    @classmethod
    def get_fuel(cls, fuel_name: str) -> FuelType:
        fuel = FuelType.objects.get(name=fuel_name)
        return fuel
