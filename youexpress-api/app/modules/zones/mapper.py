from app.modules.zones.models import Zone
from app.modules.zones.schemas import ZoneResponse


def to_zone_response(zone: Zone):
    return ZoneResponse(
        id=zone.id,
        nom=zone.nom,
        code_postal=zone.code_postal,
    )