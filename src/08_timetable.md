# Timetable Frame

In this chapter:
- [TimetableFrame](#timetableframe)
- [ServiceJourney](#servicejourney)
- [CheckConstraint](#checkconstraint)
- [TemplateServiceJourney](#templateservicejourney)
- [OccupancyView](#occupancyview)
- [TimeDemandType](#timedemandtype)
- [TimingLink](#timinglink)
- [TrainNumber](#trainnumber)
- [TypeOfService](#typeofservice)
- [ServiceJourneyInterchange](#servicejourneyinterchange)
- [InterchangeRule](#interchangerule)

In Service Frame: 
- [NoticeAssignment](06_service.md#noticeassignment)

In ServiceCalendar Frame:
- [AvailabilityCondition](07_service_calendars.md#availabilitycondition)
- [Timeband](07_service_calendars.md#timeband)

In Resource Frame: 
- [ServiceFacilitySet](09_resources.md#servicefacilityset)

## TimetableFrame
*→ [Glossary definition](A4_annex_glossary.md#timetableframe)*

### Purpose

A `TimetableFrame` contains the operational journey definitions — the actual trips that run on the network. It groups `ServiceJourney`s, `TemplateServiceJourney`s, and `ServiceJourneyInterchange` that together describe the timetabled service offering.

### Contained Elements
- `vehicleJourneys`– collection of journey types:
  -  `ServiceJourney`- describes an individual timetabled journey
  -  `TemplateServiceJourney`- describes a set of journeys repeating at a certain frequency
  -  The Swiss profile only models journeys that are available to the passengers
- `TrainNumber`- each `ServiceJourney` and `TemplateServiceJourney` is mapped to a one train number. Other transport modes have a `TrainNumber` (so it would be better called a service number).
- Each `ServiceJourney`/`TemplateServiceJourney` in the `TimetableFrame` carries a `TimeDemandTypeRef` element pointing to exactly one `TimeDemandType`. The referenced `TimeDemandType` object itself — together with the `TimingLink`s it builds on — is defined in the `ServiceFrame`, not in the `TimetableFrame`. 
  It holds the `RunTime`s (`JourneyRunTime`, per `TimingLink`) and `WaitTime`s (`JourneyWaitTime`, per stop) that together replace the deprecated `passingTimes`/`TimetabledPassingTime` mechanism (see below).
- `journeyInterchanges` – collection of ServiceJourneyInterchanges describing planned connections and through-services between journeys
- `NoticeAssignment`s- link `Notice`s to specific journeys or stop points within journeys
- `ServiceFacilitySet`s- describe the various services and facilities offered by the vehicles of a journey


### Table
- [Swiss profile NeTEx definition](../site/tables/TimetableFrame.md)

*→ [General NeTEx definition ](../xcore/netex/elements/TimetableFrame.html)*

### Example
- [Example snippet](../site/xml-snippets/TimetableFrame.xml)

*→ [Template](./templates/TimetableFrame.xml)*

### Frame Relationships
`TimetableFrame` depends on `ServiceFrame` for `JourneyPattern`s, `Line`s, `TimeDemandType`s and `TimingLink`s referenced by `ServiceJourney`s. It depends on `ResourceFrame` for `Operator` definitions. `TimetableFrame` is typically wrapped in a `CompositeFrame` within a `PublicationDelivery`.

## ServiceJourney
*→ [Glossary definition](A4_annex_glossary.md#servicejourney)*

### Purpose
A `ServiceJourney` represents a planned trip in the timetable operating on a recurring schedule. It defines the stop sequence via reference to a `JourneyPattern`, includes scheduled timing via `TimeDemandTypeRef`, and specifies operational details such as operator. Its operating days are controlled via
`AvailabilityConditionRef` (`ValidDayBits`), not via `DayType` — see [AvailabilityCondition](07_service_calendars.md#availabilitycondition). `DatedServiceJourney` is **not used** in the Swiss profile.

### Table
- [Swiss profile NeTEx definition](../site/tables/ServiceJourney.md)

*→ [General NeTEx definition ](../xcore/netex/elements/ServiceJourney.html)*

### Example
- [Example snippet](../site/xml-snippets/ServiceJourney.xml)

*→ [Template](./templates/ServiceJourney.xml)*


### Usage Notes

- **Template vs. Instance:** `ServiceJourney` directly carries its validity via `AvailabilityConditionRef`. `DatedServiceJourney` is not used in the Swiss profile.
- **Consistency:** A `ServiceJourney` must reference exactly one `JourneyPattern`. The pattern's stop sequence is authoritative.
- **Day Governance:** Operating days are controlled via `AvailabilityConditionRef` (`ValidDayBits`), not via `DayType`. `DayType`/`DayTypeAssignment` are reserved for flagging national holidays only (see [ServiceCalendarFrame](07_service_calendars.md#daytype)). `DatedServiceJourney` is not used in the Swiss profile.
- **Validation:** Ensure `JourneyPatternRef`, `LineRef`, and `OperatorRef` are consistent and reference existing objects.
- We assume that a Swiss Journey ID exists for almost every `ServiceJourney`. However, the  `@id` can't be set to `sjyid`, because for different days the `ServiceJourney` are different. Also, problematic cases: some cableways, when the frequency group is not done right (we try to remove those cases), foreign journeys. In those cases the `@id` will contain a `_gen` substring, but it still starts with the sjyid, when it exists (e.g. `ch:1:sjyid:100011:12391293:_gen_:1231` or `DE:12319123123:_gen_14`).
- A `ServiceJourney`can be associated with exactly one `ServiceJourneyPattern` and `TimeDemandType`.
- `@id` needs to be kept stable between exports if possible. However, when new variants are used for different operating days, it changes.
- Tarif codes (`TC`) and region codes (`RN`) are put into a key/value pair (see example).
- `DepartureTime` is used without UTC time zone or offset. Otherwise, the ServiceJourney would need to be duplicated form winter and summer time. and we would need additional `AvailabilityCondition`s.  For frequency purpose additional service journeys would need to be squeezed in, when during the change additional ones are needed to maintain the frequency.  In such cases UTC must be used to clarify for those additional journeys when it starts.
- We don't have a `LineRef` here, because we have it in the `ServiceJourneyPattern`.
- If there exists a sjyid for a `ServiceJourney` then it always to be put into the `privateCodes/PrivateCode` with `type="sjyid`.
- A negative `DepartureDayOffset` will be very rare. It may be used, when e.g. the train starts a day before for a different operator, and we only see it at the current day and want to preserve the operating day. 


### Calculation of Passing Times at Stops
- The departure and arrival times of a `ServiceJourney` are determined by the `ServiceJourneyPattern` and the `TimeDemandType` referenced by the `ServiceJourney`.
- Element `ServiceJourney/DepartureTime` contains the departure time at the first `ScheduledStopPoint` indicated by  `ServiceJourneyPattern/pointsInSequence/StopPointInJourneyPattern[1]`. 
- The arrival time at all subsequent `ScheduledStopPoint`s is calculated by adding the run time between the previous `ScheduledStopPoint` and the current `ScheduledStopPoint` of the `ServiceJourneyPattern`. The run times are assigned **by order**: The first `JourneyRunTime` in `TimeDemandType/runTimes` is the run time from the first to the second `StopPointInJourneyPattern`, the second one is the run time from the second to the third, and so on. A `ServiceJourneyPattern` with N `StopPointInJourneyPattern` therefore needs exactly N-1 `JourneyRunTime`s. The `TimingLink` of each `JourneyRunTime` must connect these two stops. `OnwardTimingLinkRef` is not needed.
- The departure time at each `ScheduledStopPoint` is obtained by adding `TimeDemandType/waitTimes/JourneyWaitTime/Waitime` for the `ScheduledStopPoint`. Please observe that a `ScheduledStopPoint` may be visited more than once within a `ServiceJourneyPattern` and may have different waiting times at each visit. In this case, `TimeDemandType/waitTimes/StopPointInJourneyPatternRef` will be used to override `TimeDemandType/waitTimes/ScheduledStopPointRef`. 

## Multiple visits to the same stop in a ServiceJourney and multiple usage of the same timing link in the same ServiceJourney
If a specific stop is visited multiple time this is only a problem, when there are different wait time. Usually, a `WaitTime` contains a `ScheduledStopPointRef` and is valid for all visits. If you need a different `WaitTime` then it needs to do the reference with a `StopPointInJourneyPatternRef`. The second one takes precedence, if both exist.

If the same link between two stops is traveled twice, there is one `JourneyRunTime` for each time. Both can use the same `TimingLinkRef`, also with a different `RunTime`. The order of the `JourneyRunTime`s shows which one is used.

> Example: Bus line 385 (Arolla, La Gouille – Evolène) travels from Les Haudères to Evolène twice, first in 10 minutes and later in 5 minutes. The journey has 7 stops and therefore 6 `JourneyRunTime`s. The second and the sixth one use the same `TimingLink`.

```xml
<runTimes>
  <!-- ... run time 1: La Gouille - Les Haudères -->
  <!-- run time 2: Les Haudères - Evolène, first time -->
  <JourneyRunTime id="ch:1:JourneyRunTime:385:2" version="1">
    <TimingLinkRef ref="ch:1:TimingLink:LesHauderes-Evolene" version="1"/>
    <RunTime>PT10M</RunTime>
  </JourneyRunTime>
  <!-- ... run times 3 to 5: Evolène - Les Haudères - Ferpècle - Les Haudères -->
  <!-- run time 6: Les Haudères - Evolène, second time -->
  <JourneyRunTime id="ch:1:JourneyRunTime:385:6" version="1">
    <TimingLinkRef ref="ch:1:TimingLink:LesHauderes-Evolene" version="1"/>
    <RunTime>PT5M</RunTime>
  </JourneyRunTime>
</runTimes>
```

## Very special case: two ServiceJourneys during change from summer to winter time
In this case:
- the first `ServiceJourney` is the one that is "meant"-
- if there is a second run in the second time 02:00 to 03:00, then an additional `ServiceJourney` must be created with a new `sjyid` for that given operating day and the `DepartureTime` must be indicated as UTC. E.g. `02:33:00Z`.

## JourneyPart
For `JourneyPart` see [uc05_journey_parts](uc05_journey_parts.md).

## CheckConstraint
*→ [Glossary definition](A4_annex_glossary.md#checkconstraint)*

### Purpose
Used to describe foreseeable delays caused by processes such as check-in, security screening, ticket control or immigration.

### Table
- [Swiss profile NeTEx definition](../site/tables/CheckConstraint.md)

*→ [General NeTEx definition ](../xcore/netex/elements/CheckConstraint.html)*

### Example
- [Example snippet](../site/xml-snippets/CheckConstraint.xml)

*→ [Template](./templates/CheckConstraint.xml)*

### Usage Notes
* We don't want to support `bothWays`. So only `forwards`and `backwards`are supported for `CheckDirection`.
* For `CheckProcess` we currenlty only allow `alighting`, `boarding` and `queue`.
* We currently ignore `CheckService`, `AccessFeatureType`.
* For `Congestion` we only use `queue`. This is used to model waiting times for railTransportCar and transports like funiculars.

## TemplateServiceJourney
*→ [Glossary definition](A4_annex_glossary.md#templateservicejourney)*
### Purpose
A `TemplateServiceJourney` represents a sequence of planned trips. It is similar to the `ServiceJourney`, but it is used if there is a frequency defined at which the trips are scheduled on an operating day. 

A frequency is specified in a `HeadwayJourneyGroup` (e.g. every 20 minutes). The `TemplateServiceJourney` may thus represent multiple journeys, or it could be used simply as a template for adding extra date journeys after the planning phase. 

### Table
- [Swiss profile NeTEx definition](../site/tables/TemplateServiceJourney.md)

*→ [General NeTEx definition ](../xcore/netex/elements/TemplateServiceJourney.html)*

### Example
- [Example snippet](../site/xml-snippets/TemplateServiceJourney.xml)

*→ [Template](./templates/TemplateServiceJourney.xml)*

### Usage Notes
- `HeadwayJourneyGroup` holds all the frequency-based information of the journey, as for example when the stops of the journey are serviced the first/last time and in what interval (or at which frequency, respectively). 
- Note that in addition to `HeadwayJourneyGroup`, standard NeTEx also features `RhythmicalJourneyGroup` to specifiy, e.g., departures at 15, 27 and 40 minutes past the hour - this is not used in the Swiss profile.
- For sjyid see information about [frequencies](uc14_frequencies.md) and also the remarks for the [`ServiceJourney`](#servicejourney).
- `@id` needs to be kept stable between exports.
- We don't have a `LineRef` here, because we have it in the `ServiceJourneyPattern`.
- - If there exists a sjyid for a `TemplateServiceJourney` then it always to be put into the `privateCodes/PrivateCode` with `type="sjyid`.

## TimeDemandType
*→ [Glossary definition](A4_annex_glossary.md#timedemandtype)*

## TimingLink
*→ [Glossary definition](A4_annex_glossary.md#timinglink)*

## OccupancyView

### Purpose
`OccupancyView`can be used on the `Journey` and `JourneyPart` elements. Used for predicted and planned occupancies of vehicles.


### Table
- [Swiss profile NeTEx definition](../site/tables/OccupancyView.md)

*→ [General NeTEx definition ](../xcore/netex/elements/OccupancyView.html)*

### Example
- [Example snippet](../site/xml-snippets/OccupancyView.xml)

*→ [Template](./templates/OccupancyView.xml)*

### Usage Notes
- We currently don't use OccupancyView.

## TrainNumber
*→ [Glossary definition](A4_annex_glossary.md#trainnumber)*

### Purpose

Codes assigned to particular journeys (`ServiceJourney`, `TemplateServiceJourney`) when operated by trains. `ServiceJourney`s can in principle have multiple different `TrainNumber`s whereas a `JourneyPart` can only reference a single one — however, `JourneyPart` is **not used** for modelling train number changes in the Swiss profile; use two `ServiceJourney`s linked via `ServiceJourneyInterchange` instead (see [uc05 Journey Parts](uc05_journey_parts.md)).

### Table
- [Swiss profile NeTEx definition](../site/tables/TrainNumber.md)

*→ [General NeTEx definition ](../xcore/netex/elements/TrainNumber.html)*

### Example
- [Example snippet](../site/xml-snippets/TrainNumber.xml)

*→ [Template](./templates/TrainNumber.xml)*

### Usage Note
- `@id` needs to be kept stable between exports.

## TypeOfService

### Purpose

`TypeOfService` indicates the purpose of a `ServiceJourney`, for example, whether if it is a passenger transport or a garage run-in. We only use `ch:1:TypeOfService:1`

### Table
- [Swiss profile NeTEx definition](../site/tables/TypeOfService.md)

*→ [General NeTEx definition](../xcore/netex/elements/TypeOfService.html)*

### Example
- [XML Snippet](../site/xml-snippets/TypeOfService.xml)

*→ [Template](./templates/TypeOfService.xml)*

### Usage Notes
- `@id` needs to be kept stable between exports.

The following types are currently used:

| Name	             | Description                                                                                                                                              |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| PublicJourney	    | A public passenger transport                                                                                                                             |
| ~~GarageRunOut~~	 | A garage run-out                                                                                                                                         |
| ~~GarageRunIn~~	  | A garage run-in                                                                                                                                          |
| ~~ThroughCoach~~ | 	A special type of public passenger transport that is used if a ServiceJourney is comprised of JourneyParts of other ServiceJourneys because of coupling. |

Actually there is only one allowed value that we use in the Swiss profile: Only the `PublicJourney` is to be exchanged.


## TimetabledPassingTime
> **Deprecated** - We don't use TimetabledPassingTime in RG2.0. We use TimeDemandType now.

## ServiceJourneyInterchange
*→ [Glossary definition](A4_annex_glossary.md#servicejourneyinterchange)*

### Purpose
The standard states: "In some cases, a SERVICE JOURNEY INTERCHANGE expresses an interchange between two SERVICE JOURNEYs specifically planned to be operated by the same physical vehicle. This concept is for instance used for circular lines and coupled journeys. This means that passenger information should be adapted
to the fact that the passenger should not change vehicle as the transfer is implicit. In this case it is also important that operation control staff is aware of the consequences for passengers if the operation is altered in such a way that two different vehicles are used for the two involved SERVICE JOURNEYs."

`StaySeated=true` should be used for through-services (Durchbindung) and joining (Vereinigung). While splitting (Flügelzug) technically involves different vehicle parts, the passenger does not leave the train — however, they may need to move to the correct coach. For splitting, `StaySeated=false` combined with
`ChangeWithinVehicle=true` is therefore the correct modelling. See [uc02 Joining and splitting](uc02_joining_splitting.md).

### Table

- [Swiss profile NeTEx definition](../site/tables/ServiceJourneyInterchange.md)

*→ [General NeTEx definition ](../xcore/netex/elements/ServiceJourneyInterchange.html)*

### Example
- [Example snippet](../site/xml-snippets/ServiceJourneyInterchange.xml)

*→ [Template](./templates/ServiceJourneyInterchange.xml)*

### Usage Notes
- The use cases are outlined in the use cases: splitting/joinging, remain seated in the same vehicle (between service journeys), guaranteed connections)
- `ServiceJourneyInterchange` is placed in the `TimetableFrame` within the `journeyInterchanges` collection.
- `StaySeated=true` indicates that the passenger remains in the vehicle — typically used for through-services (Durchbindung) and joining (Vereinigung). See [uc01 Durchbindung](uc01_durchbindung.md).
- `StaySeated=false` indicates that the passenger must change vehicles. This covers guaranteed and non-guaranteed connections. See [uc03 Transfers](uc03_transfers.md).
- `Guaranteed=true` explicitly marks the connection as guaranteed. 
- `MaximumWaitTime` defines how long the distributor waits — if absent, no explicit wait time is defined.
- `CrossBorder=true` must be set if the interchange crosses a national border.
- `ChangeWithinVehicle=true` indicates that in case of train splitting, the passenger may have to move to a different part of the train. Default is `false`. See [uc02 Joining and splitting](uc02_joining_splitting.md)
- `FromPointRef` and `ToPointRef` reference the `ScheduledStopPoint` at which the interchange takes place. For a line change at the same stop, both refs point to the same `ScheduledStopPoint`.
- `FromServiceJourneyRef` references the feeder journey; `ToServiceJourneyRef` references the distributor journey. Note: the deprecated elements `FromJourneyRef` / `ToJourneyRef` from RG 1.0 (`JourneyMeeting`) must not be used.
- Element order must follow the XSD sequence: `StaySeated` → `CrossBorder` → `ChangeWithinVehicle` → `MaximumWaitTime` → `FromPointRef` / `ToPointRef` → `FromServiceJourneyRef` / `ToServiceJourneyRef`.
- Make sure not to generate identical `ServiceJourneyInterchange`s. Reuse them where possible.
- `@id` should be kept stable between exports.

## InterchangeRule
> **Deprecated** — `InterchangeRule` is replaced by `ServiceJourneyInterchange` in RG 2.0.  
> See [uc03 Transfers](uc03_transfers.md) for the current modeling approach.

*→ [Glossary definition](A4_annex_glossary.md#interchangerule)*

## AvailabilityCondition 
*→ [see ServiceCalendarFrame](./07_service_calendars.md#availabilitycondition)*

## Timeband 
*→ [see ServiceCalendarFrame](./07_service_calendars.md#timeband)*


## NoticeAssignment
*→ [see ServiceFrame](./06_service.md#noticeassignment)*


## ServiceFacilitySet
*→ [see ResourceFrame](./09_resources.md#servicefacilityset)*

