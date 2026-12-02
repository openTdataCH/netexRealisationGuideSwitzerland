# Parking

Currently only very minimal as we don't have more information (e.g. no coordinates).

*Table: Parking*

| Sub | Element | Usage | Card | Type | Description | Note |
|-----|---------|-------|------|------|-------------|------|
|  | @id | mandatory | 1..1 | xsd:string | Attribute id | |
|  | @version | mandatory | 1..1 | xsd:string | Attribute version | |
|  | privateCodes | expected | 1..1 | PrivateCodesStructure |  |  |
| + | PrivateCode | expected | 0..* | PrivateCodeStructure |  | SLOID, mandatory if a SLOID exists. |
| ++ | @type | mandatory | 1..1 | xsd:string | Attribute type | |
|  | Name | optional | 0..1 | MultilingualString | Name of PARKING PROPERTIes.+V1.2.2 |  |
|  | ParentSiteRef | mandatory | 0..1 | SiteRefStructure |  |  |
|  | parkingAreas | optional | 0..1 | parkingAreas_RelStructure | PARKING AREAs within PARKING. |  |
| + | ParkingArea | optional | 0..* | ParkingArea_VersionStructure | Area within a PARKING. | Used to tell there is parking for handicapped people |
| ++ | parkingProperties | optional | 1..1 | parkingProperties_RelStructure | Properties of PARKING AREA |  |
| +++ | ParkingProperties | optional | 1..* | ParkingProperties_VersionedChildStructure | Properties of a PARKING. |  |
| ++++ | ParkingUserTypes | optional | 0..1 | ParkingUserListOfEnumerations | Type of users: disabled, all etc. | Will be exported from ATLAS for ERA TSI PRM (`all`: Parkplatz - "Parkplätze"; `registeredDisabled`: Parkplatz - "Parkplätze für Gehbehinderte"). |
