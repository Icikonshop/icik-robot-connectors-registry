# ICIK Robot Connectors Registry

![Concept illustration — not a real product or certification](assets/registry-hero.png)

**Connector compatibility registry / Registre de compatibilité des connecteurs**

[English](#english) · [Français](#français)

## English

An Icikonshop Robotics initiative supporting future interoperability.

### Planned scope

Proposed metadata: manufacturer, model, firmware, maintainer, license, capabilities, permissions, dependencies, safety, test evidence, dates and revocation. Proposed validation levels: experimental, simulation, laboratory, internally validated and manufacturer-approved only with documented evidence.

### Participation and status

Propose requirements through [GitHub Issues](https://github.com/Icikonshop/icik-robot-connectors-registry/issues). Use synthetic data; do not disclose credentials, personal information or proprietary third-party code. Physical integration requires explicit authorization and independent safety controls.

Early-stage public presentation. No actual registry entries, certification or verified compatibility. Licensing remains under review; no open-source license is granted.

## Français

Une initiative d'Icikonshop Robotics pour la future interopérabilité.

### Périmètre envisagé

Métadonnées envisagées : fabricant, modèle, firmware, mainteneur, licence, capacités, permissions, dépendances, sécurité, preuves de tests, dates et révocation. Niveaux envisagés : expérimental, simulation, laboratoire, validation interne et approbation fabricant uniquement sur preuve documentée.

### Participation et statut

Proposez vos besoins via les [Issues GitHub](https://github.com/Icikonshop/icik-robot-connectors-registry/issues). Utilisez des données fictives ; ne divulguez ni identifiants, ni données personnelles, ni code propriétaire tiers. L'intégration physique exige une autorisation explicite et des contrôles de sécurité indépendants.

Présentation publique en phase initiale. Aucune entrée effective, certification ni compatibilité vérifiée. Les licences restent en étude ; aucune licence open source n'est accordée.

## Prototype / Brouillon v0.1.0

Draft v0.1.0 provides a local registry and query CLI using the connector schema. It validates metadata, rejects duplicate IDs/versions, and filters out experimental and revoked entries when searching supported fictional capabilities. The returned status is metadata, not independent evidence of real compatibility.

Le brouillon v0.1.0 fournit un registre local et une CLI utilisant le schéma des connecteurs. Il valide les métadonnées, refuse les doublons identifiant/version et exclut les entrées expérimentales et révoquées lors de la recherche. Les statuts sont des métadonnées, pas une preuve indépendante de compatibilité réelle.

Use an isolated Python environment / Utiliser un environnement Python isolé :

```sh
python -m pip install -r requirements.txt
python registry.py examples/demo-connector.json --capability read-status
python -m unittest discover -s tests -v
```

[Local licensing / Licences](LICENSING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

## Related projects / Projets associés

- [icik-robot-connectors](https://github.com/Icikonshop/icik-robot-connectors)
- [icik-robot-brain-sdk](https://github.com/Icikonshop/icik-robot-brain-sdk)
- [ICIK Robotics Community](https://github.com/Icikonshop/icik-robotics-community)

## Community documents / Documents communautaires

- [CONTRIBUTING](https://github.com/Icikonshop/icik-robotics-community/blob/main/CONTRIBUTING.md)
- [CODE_OF_CONDUCT](https://github.com/Icikonshop/icik-robotics-community/blob/main/CODE_OF_CONDUCT.md)
- [SECURITY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SECURITY.md)
- [GOVERNANCE](https://github.com/Icikonshop/icik-robotics-community/blob/main/GOVERNANCE.md)
- [LICENSING](https://github.com/Icikonshop/icik-robotics-community/blob/main/LICENSING.md)
- [ROADMAP](https://github.com/Icikonshop/icik-robotics-community/blob/main/ROADMAP.md)
- [SAFETY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SAFETY.md)
- [PARTNERSHIPS](https://github.com/Icikonshop/icik-robotics-community/blob/main/PARTNERSHIPS.md)

© 2026–2027 Icikonshop SASU. See / Voir [LICENSING.md](LICENSING.md).
