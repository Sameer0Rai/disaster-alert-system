
export default function IncidentCard({incident}){

const colors={
"Fire Disaster":"#ff4444",
"Water Disaster":"#2277ff",
"Infrastructure Damage":"#ff8800",
"Land Disaster":"#22cc66"
}

const color=colors[incident.disasterType]||"#888"

return(
<div className="feedcard">
<div className="bar" style={{background:color}}></div>
<div>
<div><b>{incident.disasterType}</b></div>
<div>{incident.caption}</div>
<div>{incident.location} • {incident.reporter} • {Math.round(incident.confidence*100)}%</div>
</div>
</div>
)

}
