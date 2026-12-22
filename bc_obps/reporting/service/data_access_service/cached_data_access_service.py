from typing import Any

from django.core.cache import cache
from django.db.models import Model, QuerySet
from reporting.models.emission_category import EmissionCategory
from reporting.models.reporting_field import ReportingField


class CachedDataAccessService[T: Model]:
    """
    Generic class for a data access service caching a list of
    program data records susceptible to be accessed often.

    Note: program records are not expected to change during regular use and should only
    be updated with the release cycle.

    Dynamic update will require invalidating the cache.
    """

    def __init__(self, model_cls: type[T]):
        self.model_cls = model_cls

    def get_cache_key(self) -> str:
        return self.model_cls.__name__

    def get_all(self) -> QuerySet[T]:
        cached_data: QuerySet[T] | None = cache.get(self.get_cache_key())
        if cached_data:
            return cached_data
        else:
            objects = self.model_cls._default_manager.all()
            cache.set(self.get_cache_key(), objects, 60 * 60 * 24 * 1)  # 1 day
            return objects

    def get_object(self, **kwargs: dict[str, Any]) -> T:
        object: T = self.model_cls._default_manager.get(**kwargs)
        return object


EmissionCategoryDataAccessService = CachedDataAccessService(EmissionCategory)
ReportingFieldDataAccessService = CachedDataAccessService(ReportingField)
