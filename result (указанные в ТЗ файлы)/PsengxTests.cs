using IncidentDesk;

public class PsengxTests
{
    private static readonly User reporterA = new User("dasha", "alpha", Role.Reporter);
    private static readonly User reporterB = new User("kolya", "alpha", Role.Reporter);

    [Fact]
    public void Reporter_ListContainsOnlyHisIncidents()
    {
        IncidentDeskService desk = new IncidentDeskService();
        User reporterOtherTeam = new User("masha", "beta", Role.Reporter);

        Incident ownIncident = desk.Create(reporterA, "Не работает авторизация", Severity.Normal);
        Incident anotherAuthorIncident = desk.Create(reporterB, "Опять что-то сломалось", Severity.Critical);
        desk.Create(reporterOtherTeam, "Проблема с сервером", Severity.Normal);

        IReadOnlyList<Incident> incidents = desk.List(reporterA);

        Assert.Contains(incidents, incident => incident.Id == ownIncident.Id);
        Assert.DoesNotContain(incidents, incident => incident.Id == anotherAuthorIncident.Id);
    }
    [Fact]
    public void Auditor_CannotCloseIncident_AccessDeniedException()
    {
        IncidentDeskService desk = new IncidentDeskService();
        User auditor = new User("auditor", "audit", Role.Auditor);
        Incident incident = desk.Create(reporterA, "Не трогать", Severity.Critical);

        Assert.Throws<AccessDeniedException>(() => desk.Close(auditor, incident.Id));

        Assert.Equal(incident, desk.Get(reporterA, incident.Id));
    }
    [Fact]
    public void Reporter_CannotRenameWorkingIncident_InvalidIncidentStateException()
    {
        IncidentDeskService desk = new IncidentDeskService();
        User responder = new User("kolya", "alpha", Role.Responder);
        User coordinator = new User("teamlead", "alpha", Role.Coordinator);

        Incident incident = desk.Create(reporterA, "Что-то пошло не так", Severity.Normal);
        desk.Assign(coordinator, incident.Id, responder);
        desk.Start(responder, incident.Id);

        Assert.Throws<InvalidIncidentStateException>(
            () => desk.Rename(reporterA, incident.Id, "ура, теперь всё нормально"));

        Assert.Equal("Что-то пошло не так", desk.Get(reporterA, incident.Id).Title);
        Assert.Equal(IncidentStatus.InProgress, desk.Get(reporterA, incident.Id).Status);
    }
    [Fact]
    public void Reporter_CannotGetOtherReportersIncident_AccessDeniedException()
    {
        IncidentDeskService desk = new IncidentDeskService();

        Incident anotherAuthorsIncident = desk.Create(
            reporterB, "это моё", Severity.Critical);

        Assert.Throws<AccessDeniedException>(
            () => desk.Get(reporterA, anotherAuthorsIncident.Id));
    }
}