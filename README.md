## Workshop Sécurité — Partie A

### Failles observées à l'étape A1
1. **Absence d'authentification en création/lecture** : n'importe quel client anonyme peut créer une expédition via `POST /api/expeditions/` (`201 Created`).
2. **Absence d'autorisation en suppression/modification** : n'importe quel client anonyme peut supprimer une expédition via `DELETE /api/expeditions/<id>/` (`204 No Content`).
3. **Usurpation d'entreprise (Mass Assignment / IDOR)** : le champ `entreprise` est fourni dans le corps JSON du `POST`, permettant à n'importe qui de publier une expédition au nom d'une autre entreprise.