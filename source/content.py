# Each job has a descriptive name, scope and a question for the initial enquiry.
trades = {
'plumbing': ('Plumbing', 'Plumbing repairs & installations',
'From a dripping tap to a new kitchen sink, get help with the pipes, fittings and appliances you use every day.',
[
('Leak detection & pipe repairs','A damp cupboard, a stain on a ceiling or a patch of wet flooring can all be signs of a leaking pipe. We can trace the source and discuss access before opening up a wall or floor.','Where did you first see water, and is it still spreading?'),
('Taps & sinks','Replace a worn mixer, fix a persistent drip or fit a sink as part of a kitchen update. We can also connect a new outdoor tap.','Is the tap leaking at the spout, at the base or underneath the sink?'),
('Pipe installation','New supply and waste pipes for a change of layout, an extra basin or a utility room. The pipe route and access affect the work involved.','Are you moving a fitting or adding a new one?'),
('Appliance connections','Connect a washing machine or dishwasher to the water supply and waste. We can look at new connections if the appliance is moving.','Do you already have a water valve and waste connection nearby?'),
('Filters & water heaters','Ask about fitting a water softener, a drinking water filter or a compact electric water heater below a sink.','Which unit are you considering, and where will it go?')],
[('Can I supply my own tap?', 'Yes, you can ask for fitting only. Send the model details before ordering so the team can check the connections and available space.'),('What if my sink is slow to empty?', 'Our drainage page covers slow sinks and blocked waste pipes. If there’s also a leak underneath, mention both when you call.')]),
'electrical': ('Electrical','Electrical repairs & installations',
'Need more sockets, better lighting or a new consumer unit? Talk through the job with a local electrician, from a single fitting to a full rewire.',
[
('Sockets & switches','Replace worn fittings or plan new sockets and light switches around furniture, appliances and workspaces.','How many points do you need, and in which rooms?'),
('Lighting installation','Fit ceiling lights, wall lights, chandeliers or outdoor security lighting. Heavy fittings may need extra support.','Are there existing light points where the new fittings will go?'),
('Faults & repairs','If lights flicker, sockets stop working or a circuit keeps tripping, ask for an assessment to identify the cause. Leave suspect equipment alone.','What stopped working and when did it start?'),
('Fuse boxes & consumer units','Discuss replacing an older fuse box or adapting the installation for changing electrical needs. Ask which tests, certificates and notifications apply.','Are you making changes to any circuits at the same time?'),
('Full & partial rewiring','Plan cabling, socket positions, access and reinstatement for a room, extension or entire property.','Will the property be occupied during the work?'),
('Hobs & CCTV','Arrange connections for an electric hob or discuss camera positions and cabling for a security system.','Which model is being installed, and is there an existing connection?')],
[('Can new wiring be fitted during a renovation?', 'It helps to plan the locations of lights, switches and sockets before plastering or tiling. Include a floor plan with your email if you have one.'),('What paperwork should I ask about?', 'Ask the electrician which installation or minor works certificate applies and whether the work is notifiable under Building Regulations. Confirm responsibility for any notification in writing.')]),
'drainage': ('Drainage','Blocked sinks & drains',
'Whether one basin drains slowly or several outlets are backing up, tell us what’s affected so we can plan the right visit.',
[
('Kitchen sink blockages','Water pooling in the sink or returning through a nearby appliance waste could point to a blockage along the kitchen waste run.','Does it happen when the washing machine or dishwasher empties?'),
('Blocked showers & basins','Get help with a slow shower tray, a gurgling basin or standing water in a bath. We can look at the accessible waste pipework and traps.','Is the problem limited to one fitting?'),
('Toilets & macerators','A toilet that will not empty needs a different approach from one that will not refill. We also handle compact macerator systems.','Is it a conventional toilet or a pumped system?'),
('Outside drains & downpipes','Ask about clearing private drains, blocked gullies and downpipes. Shared sewers may be the responsibility of your water company.','Does the problem affect neighbouring properties too?')],
[('Should I mention drain cleaners?', 'Yes. For everyone’s safety, tell the team about any product used, the approximate amount and when you used it.'),('What if water is coming back up?', 'Stop using the affected fittings, keep away from contaminated water and call to discuss urgent attendance. If anyone is in immediate danger, call 999.')]),
'bathrooms': ('Bathrooms','Bathroom fitting & repairs',
'Replace a single fitting or plan a bathroom from the pipework out. Our team covers plumbing, electrics, tiling and finishing.',
[
('Bathroom renovations','Plan the layout, water and waste connections, lighting, tiling and final fittings together. Discuss which parts of the existing room you want to keep.','Do you want to keep the current layout or move any fittings?'),
('Showers & trays','Install or repair a shower, change a mixer or replace a shower tray. Electric showers may need separate electrical work.','Is your current shower electric or supplied by hot and cold pipes?'),
('Toilets & basins','Replace a basin and mixer, repair a cistern that constantly runs, or fit a new WC and reconnect the waste.','Is the pipework visible or built into a cabinet or wall?'),
('Baths & sealing','Fit a bath, renew deteriorating sealant or investigate water showing up around a bath or shower enclosure.','Is there visible damage around the seal or in the room below?')],
[('Can you help with just one fitting?', 'Yes. A basin tap, toilet mechanism or shower can be discussed as a standalone job.'),('How do I prepare for a bathroom quote?', 'Include rough room dimensions, the fittings you want and whether this is your only bathroom. A photo of the layout can help with access planning.')]),
'building': ('Building work','Building work & finishing',
'From replacing tiles around a basin to repairing guttering, arrange the finishing work alongside your plumbing and electrics.',
[
('Tiling & flooring','Plan tile replacement after a leak, new bathroom walls or a change of flooring. The surface underneath can affect preparation time.','What is the approximate area, and have you chosen the finish?'),
('Roofing & guttering','Discuss leaking gutters, damaged downpipes or a roof repair. Height and access help determine what equipment a visit will require.','Where is the damage visible from ground level?'),
('Kitchen worktops','Replace an existing worktop and coordinate cut-outs, sink plumbing and appliance connections.','Which worktop material are you considering?'),
('Decking & garden work','Arrange repairs or changes to outdoor areas, including decking and garden improvements.','How large is the area, and is there direct outdoor access?')],
[('Can I combine tiling and plumbing?', 'Yes. Include both in the same request so the team can consider the order of work, access and time needed between trades.'),('Will making good be included?', 'Ask for preparation, repairs to surrounding finishes and waste removal to be listed in the quote so it’s clear which items are covered.')])
}
general_faq = [
('Which areas do you cover?', 'We’re based in Edgware and work in the surrounding area. Use the postcode checker or call with the first part of your postcode to check availability.'),
('How much will my job cost?', 'It depends on the work, the parts and how easy it is to reach the problem. Ask for the total including any visit fee and VAT before agreeing to a booking.'),
('Can you help with more than one trade?', 'Yes. For example, a bathroom refit can involve a plumber, an electrician and a tiler. Describe the whole project in one request and choose “Several trades” on the form.'),
('Can I request an urgent visit?', 'Call us directly for current availability. Email and text requests are for planned jobs. If there’s immediate danger, call 999. For a suspected gas leak, get outside and call 0800 111 999.'),
('Does a quote request book an appointment?', 'No. Once you send your message, the team can discuss your job and agree a time and any charges with you separately.')
]
