# StopPlaceEntrance

*Table: StopPlaceEntrance*

| Sub | Element | Usage | Card | Type | Description | Note |
|-----|---------|-------|------|------|-------------|------|
|  | privateCodes | expected | 1..1 | PrivateCodesStructure |  |  |
| + | PrivateCode | expected | 0..* | PrivateCodeStructure |  | Mandatory if a SLOID exists. |
| ++ | @type | mandatory | 1..1 | xsd:string | Attribute type | |
|  | Name | mandatory | 0..1 | MultilingualString | Name of STOP PLACE. | Will be exported from ATLAS for ERA TSI PRM (Referenzpunkt - "Bezeichnung"). |
|  | Description | optional | 0..1 | MultilingualString |  | Will be exported from ATLAS for ERA TSI PRM (Referenzpunkt - "Hinweise zum Referenzpunkt"). |
|  | [Centroid](Centroid.md) | expected | 0..1 | SimplePoint_VersionStructure | Centre Coordinates of ZONE. | Will be exported from ATLAS for ERA TSI PRM. |
|  | [AccessibilityAssessment](AccessibilityAssessment.md) | mandatory | 0..1 | AccessibilityAssessment_VersionedChildStructure | Accessibility values associated with LEVEL. | Accessibility. |
|  | LevelRef | expected | 0..1 | LevelRefStructure |  | Required if more than 1 level present. |
|  | DroppedKerbOutside | optional | 0..1 | boolean | Whether nearest crossing to ENTRANCE has dropped kerb. | Will be exported from ATLAS for ERA TSI PRM (only set to `true` if Verbindung from Parkplatz with "Stufenfreier Zugang" = Ja). To indicate starting point relevant for AccessibilityAssessments of Quays etc. |
|  | DropOffPointClose | optional | 0..1 | boolean | Whether there is a drop off point close by to ENTRANCE. | Will be exported from ATLAS for ERA TSI PRM (only set to `true` if Verbindung from Parkplatz with "Stufenfreier Zugang" = Ja). To indicate starting point relevant for AccessibilityAssessments of Quays etc. |
