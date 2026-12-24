"""LIS menu data is split into stable source ids, transient view ids and route data."""
MENU_JS = """() => Object.entries(MenuTree.nodes).map(([key,value]) => ({
    key,parent:key.split(MenuTree.divider)[0],
    sourceId:key.split(MenuTree.divider).slice(1).join(MenuTree.divider),
    title:MenuTree.getAttribute(value,'text'),
    url:MenuTree.getAttribute(value,'url'),data:MenuTree.getAttribute(value,'data')
})).map(n=>({...n,url:n.url+(n.data?(n.url.includes('?')?'&':'?')+n.data:'')}))"""


def resolve_frame(page, value='fraInterface'):
    """Resolve a fresh frame; never silently choose one of duplicate names."""
    if value == 'top':
        return page.main_frame
    if isinstance(value, int):
        if value < 0:
            raise ValueError('Frame index must be nonnegative')
        return page.frames[value]
    if isinstance(value, str) and value.startswith('top/'):
        frame = page.main_frame
        for part in value.split('/')[1:]:
            if not part.isdigit():
                raise ValueError('Use numeric indexPath from inspect, e.g. top/0/1')
            index = int(part)
            if index >= len(frame.child_frames):
                raise ValueError('Frame path no longer exists; inspect windows again: ' + value)
            frame = frame.child_frames[index]
            if frame.is_detached():
                raise ValueError('Frame path no longer exists; inspect windows again: ' + value)
        return frame
    matches = [frame for frame in page.frames if frame.name == value and not frame.is_detached()]
    if not matches:
        raise ValueError('Frame not found: ' + str(value))
    if len(matches) != 1:
        if value == 'fraMenu':
            roots = [frame for frame in matches if frame.parent_frame is page.main_frame]
            if len(roots) == 1:
                return roots[0]
        # Gateway frames and nested Main.jsp shells form one chain. Only its
        # terminal business frame is actionable; siblings remain ambiguous.
        if value == 'fraInterface':
            def ancestor_of(parent, child):
                node = child.parent_frame
                while node:
                    if node is parent:
                        return True
                    node = node.parent_frame
                return False
            leaves = [f for f in matches if not any(ancestor_of(f, other) for other in matches)]
            if len(leaves) == 1:
                return leaves[0]
            from frame_observer import frame_in_viewport
            active = [f for f in leaves if frame_in_viewport(f)]
            if len(active) == 1:
                return active[0]
        raise ValueError('Ambiguous frame name: ' + str(value) + '; inspect frame=top and use its numeric indexPath')
    return matches[0]
