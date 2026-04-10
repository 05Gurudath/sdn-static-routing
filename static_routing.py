from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

def _handle_ConnectionUp(event):
    log.info("Switch connected")

def _handle_PacketIn(event):
    packet = event.parsed
    in_port = event.port

    msg = of.ofp_flow_mod()
    if in_port == 1:
        msg.match.in_port = 1
        msg.actions.append(of.ofp_action_output(port=2))
        event.connection.send(msg)
        log.info("h1 -> h2 allowed")

    elif in_port == 2:
        msg.match.in_port = 2
        msg.actions.append(of.ofp_action_output(port=1))
        event.connection.send(msg)
        log.info("h2 -> h1 allowed")
    elif in_port == 3:
        log.info("Traffic from h3 blocked")
        return

def launch():
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
