from unittest.mock import MagicMock, patch

import pytest

from app.core.errors import ConflictError
from app.schemas.groupe import GroupeCreate
from app.services.etudiant_service import EtudiantService
from app.services.groupe_service import GroupeService


@pytest.mark.parametrize("service,repository", [
    (EtudiantService, "app.services.etudiant_service.EtudiantRepository"),
    (GroupeService, "app.services.groupe_service.GroupeRepository"),
])
def test_preserve_history(service, repository):
    with patch(repository) as factory:
        repo = factory.return_value
        repo.has_history.return_value = True
        instance = service(MagicMock())
        with pytest.raises(ConflictError):
            instance.delete(3)
        repo.delete.assert_not_called()
        repo.has_history.return_value = False
        instance.delete(3)
        repo.delete.assert_called_once_with(3)


@patch("app.services.groupe_service.AtelierRepository.lock", return_value=True)
def test_group_capacity_and_transfer(_lock):
    with patch("app.services.groupe_service.GroupeRepository") as factory:
        service = GroupeService(MagicMock())
        repo = factory.return_value
        repo.count_confirmees.return_value = 4
        repo.atelier_id.return_value = 2
        repo.has_history.return_value = True
        form = GroupeCreate(id_atelier=2, nom_groupe="A",
                            date_atelier="2026-11-07T10:00", capacite=3)
        with pytest.raises(ConflictError):
            service.update(1, form)
        form.capacite = 4
        form.id_atelier = 3
        with pytest.raises(ConflictError):
            service.update(1, form)
        repo.update.assert_not_called()
        form.id_atelier = 2
        service.update(1, form)
        repo.update.assert_called_once_with(1, form.model_dump())
