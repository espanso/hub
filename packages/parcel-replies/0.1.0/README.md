# Parcel replies for customer support

Help a customer pick up a parcel, trace a handoff or find out what happens after a missed delivery. Copy an English or Spanish reply below, or type the shortcut in your help desk with Espanso. Include the final semicolon.

**[Copy ready-to-send text without installing Espanso](https://github.com/founden-bot/parcel-replies/blob/main/replies.md)**

**Start with the latest tracking scan.** If the parcel has changed carriers, use `:pkg-handoff;` or `:pkg-handoff-es;`. For a return already under way, use `:pkg-return;` or `:pkg-return-es;`. Both go straight to the sender without a call.

**Calling is optional.** The `:pkg-` replies contain no links. If a reader outside the US and its territories cannot dial the published number, a separate `:web-` shortcut adds the matching paid browser option. The links below open the number and current rate without placing a call. Time in menus and on hold counts. Keep any free support options in your reply.

## USPS Customer Care

**+1 800 275 8777** · [Check the price of a browser call to USPS Customer Care](https://internationalcall.co/call/call-from-browser?utm_source=github&utm_medium=guide&utm_campaign=support-call&utm_content=usps-customer-care#call/US/18002758777)

**English** · `:pkg-usps;`

If USPS is holding your parcel, check the pickup notice first. Have the tracking number ready and ask USPS at +1 800 275 8777 which office has it, what ID to bring and the last day to collect it.

Optional paid calling instructions · `:web-usps;`

**Español** · `:pkg-usps-es;`

Si USPS tiene tu paquete en espera, revisa el aviso de recogida. Ten a mano el número de seguimiento y pregunta a USPS en el +1 800 275 8777 en qué oficina está, qué identificación necesitas y cuál es el último día para recogerlo.

Opción de pago para llamar desde el extranjero · `:web-usps-es;`

## USPS Tracking

**+1 800 222 1811** · [Check the price of a browser call to USPS Tracking](https://internationalcall.co/call/call-from-browser?utm_source=github&utm_medium=guide&utm_campaign=support-call&utm_content=usps-tracking#call/US/18002221811)

**English** · `:pkg-tracking;`

Check the last scan in USPS Tracking. If the parcel has stopped moving, call USPS Tracking at +1 800 222 1811 with the tracking number and scan date. Ask which carrier has it now and whether the sender needs to open an inquiry.

Optional paid calling instructions · `:web-tracking;`

**Español** · `:pkg-tracking-es;`

Revisa el último registro en USPS Tracking. Si el paquete no avanza, llama al +1 800 222 1811 con el número de seguimiento y la fecha del registro. Pregunta qué empresa tiene el paquete y si el remitente debe iniciar una investigación.

Opción de pago para llamar desde el extranjero · `:web-tracking-es;`

## UPS US

**+1 800 742 5877** · [Check the price of a browser call to UPS US](https://internationalcall.co/call/call-from-browser?utm_source=github&utm_medium=guide&utm_campaign=support-call&utm_content=ups-customer-service#call/US/18007425877)

**English** · `:pkg-ups;`

If UPS missed you in the US, check the delivery notice or tracking page for the next step. You can ask UPS at +1 800 742 5877 whether another attempt is planned or the parcel is going to a pickup point. Confirm the address and deadline before going.

Optional paid calling instructions · `:web-ups;`

**Español** · `:pkg-ups-es;`

Si UPS intentó entregar tu paquete en EE. UU., revisa el aviso o el seguimiento. Pregunta a UPS en el +1 800 742 5877 si habrá otro intento o si debes recogerlo en un punto de entrega. Confirma la dirección y el plazo antes de ir.

Opción de pago para llamar desde el extranjero · `:web-ups-es;`

## FedEx US

**+1 800 463 3339** · [Check the price of a browser call to FedEx US](https://internationalcall.co/call/call-from-browser?utm_source=github&utm_medium=guide&utm_campaign=support-call&utm_content=fedex-us#call/US/18004633339)

**English** · `:pkg-fedex;`

If FedEx needs a signature for a US delivery, check the door tag or tracking page. Call FedEx at +1 800 463 3339 with the tracking number to ask who can sign, when the next attempt is and whether pickup is available.

Optional paid calling instructions · `:web-fedex;`

**Español** · `:pkg-fedex-es;`

Si FedEx requiere una firma para una entrega en EE. UU., revisa el aviso o el seguimiento. Llama a FedEx al +1 800 463 3339 con el número de seguimiento para preguntar quién puede firmar, cuándo volverán y si puedes recoger el paquete.

Opción de pago para llamar desde el extranjero · `:web-fedex-es;`

## Australia Post

**+61 3 8340 7239** · [Check the price of a browser call to Australia Post](https://internationalcall.co/call/call-from-browser?utm_source=github&utm_medium=guide&utm_campaign=support-call&utm_content=australia-post-overseas#call/AU/61383407239)

**English** · `:pkg-auspost;`

If the last scan names Australia Post, check the collection notice for the post office and deadline. From overseas, ask Australia Post at +61 3 8340 7239 whether someone else can collect your parcel and which documents they need.

Optional paid calling instructions · `:web-auspost;`

**Español** · `:pkg-auspost-es;`

Si el último registro indica Australia Post, revisa la oficina y el plazo en el aviso de recogida. Desde el extranjero, pregunta a Australia Post en el +61 3 8340 7239 si otra persona puede recoger el paquete y qué documentos necesita.

Opción de pago para llamar desde el extranjero · `:web-auspost-es;`

## Use in a help desk

With Espanso installed, review [the plain text shortcuts](https://github.com/founden-bot/parcel-replies/blob/main/packages/parcel-replies/0.1.0/package.yml), then run the following command to install directly from the publisher.

```sh
espanso install parcel-replies --git https://github.com/founden-bot/parcel-replies --external
```

For example, type `:pkg-usps;` in a draft for a customer with a pickup notice. Review the reply. If their phone cannot reach the US number, add `:web-usps;` on a new line. For Spanish, use `:pkg-usps-es;` and `:web-usps-es;`.

You can also copy the text from [package.yml](https://github.com/founden-bot/parcel-replies/blob/main/packages/parcel-replies/0.1.0/package.yml) into a saved reply. Each shortcut inserts text only. It runs no scripts and reads no customer data. Never put tracking numbers, addresses or access codes in a call link.

Published by InternationalCall.co, the paid calling service behind the optional links. Independent of the carriers. Numbers checked on 1 January 2027 against USPS Help, UPS US Contact Us, FedEx US Customer Support Hotlines and Australia Post Complaints and Feedback. Check the carrier’s current instructions before sending.
