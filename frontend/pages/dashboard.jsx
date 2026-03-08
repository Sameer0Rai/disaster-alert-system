
import {useState} from "react"
import Upload from "../components/Upload"
import Feed from "../components/Feed"


const mock=[
{ id:1, disasterType:"Fire Disaster", caption:"Wildfire spreading near hills", location:"Los Angeles, CA", reporter:"J. Martinez", confidence:0.94 },
{ id:2, disasterType:"Water Disaster", caption:"Floods overtaking streets", location:"Houston, TX", reporter:"A. Chen", confidence:0.88 },
{ id:3, disasterType:"Infrastructure Damage", caption:"Bridge collapse reported", location:"Miami, FL", reporter:"K. Williams", confidence:0.91 },
{ id:4, disasterType:"Land Disaster", caption:"Landslide blocking highway", location:"Denver, CO", reporter:"M. Johnson", confidence:0.85 }
]

export default function Dashboard(){

const[incidents,setIncidents]=useState(mock)
const[loading,setLoading]=useState(false)

async function submit(form,file){

setLoading(true)

try{

const fd=new FormData()
fd.append("caption",form.caption)
fd.append("location",form.location)
fd.append("reporter",form.reporter)
fd.append("contact",form.contact)
fd.append("notes",form.notes)
if(file)fd.append("image",file)

const res=await fetch("http://127.0.0.1:8000/analyze",{method:"POST",body:fd})
const data=await res.json()

const newIncident={
id:Date.now(),
disasterType:data.disaster_type||"Unknown",
caption:form.caption,
location:form.location,
reporter:form.reporter,
confidence:data.confidence||0.5
}

setIncidents(prev=>[newIncident,...prev])

}catch(e){console.error(e)}

setLoading(false)

}

return(
<div className="container">

<h1 className="title">AI Disaster Dashboard</h1>

<div className="grid">

<div>
<Upload onSubmit={submit} loading={loading}/>
<Feed incidents={incidents}/>
</div>

<div className="card">
<div className="map">Incident Map (placeholder)</div>
</div>

</div>

</div>
)

}
