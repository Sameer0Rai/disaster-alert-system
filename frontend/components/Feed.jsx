
import IncidentCard from "./IncidentCard"

export default function Feed({incidents}){

return(
<div className="feed">
{incidents.map(i=>(
<IncidentCard key={i.id} incident={i}/>
))}
</div>
)

}
