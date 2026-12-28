# Location matching

## Choose the first search

| Visible feature | Look for | Check separately |
|---|---|---|
| A place name or distinctive inscription | Public gazetteers, municipal records and maps in the local script | The shape of the surrounding square, street or shore |
| A public business or attraction | Official branch lists, public floor plans and venue photographs | The entrance, column spacing and neighboring facade |
| Road signs or transit markings | Public route diagrams, street layouts and station maps | A shelter, road bend or fixed building visible from the same side |
| A skyline, monument or bridge | Named public landmarks, city panoramas and overhead imagery | Which structure overlaps another and the position of the water or street |
| Hills, shoreline or a river | Contours, drainage, islands and the order of bends | A second ridge, rock gap or tributary |
| Several views in a video | The clearest frame of the landmark and a wider frame showing its setting | An unbroken view connecting the two landmarks |

A directory, map label and search summary can all repeat one source. Seek a separate capture of the candidate or a different type of spatial evidence. With no access to a comparison, state only the area that the visible evidence supports.

## Build a candidate set

- Transcribe text literally. Try ambiguous letters, alternate transliterations and local names. Distinguish a destination on an arrow from the place where the sign stands.
- Start with a distinctive term and the likely type of place. Repeat without a presumed city. If a search for an amenity fails, search the enclosing building. A café may appear only in the museum’s plan.
- Use broad clues to choose where to look. Architecture, language, vegetation, traffic side and packaging can each span multiple countries. Count related clues once.
- Consider alternative physical explanations. An apparent lake might be a snow-covered field. What would an inlet, shoreline path or perimeter fence look like under each explanation?
- Keep the closest rival. When there is a proposed answer, make at least one search that could reveal a different place.

## Test the spatial arrangement

1. Draw a simple left-to-right or near-to-far sequence of fixed features. Include a corner, elevation change, gap or overlap. Mark which parts of the scene lie outside the image.
2. Compare equivalent kinds of views. Overhead imagery can test the angle of a crossing and the bend in a road. A ground photo can test an entrance, stair access or facade. Confirm map orientation before reading a compass direction.
3. Predict an unused detail for each plausible site. If an arch selected the venue, check which side the tower appears on and whether a path passes beneath the arch. A shared design alone leaves both candidates open.
4. Test whether a missing feature should be visible at that scale, angle and season. Renovations, trees, foreshortening and gaps in imagery can hide it. An incompatible fixed layout in a comparable view is stronger evidence against a candidate.
5. Name only the public place that survives the comparison. If the image shows a landmark from afar, name the landmark and leave the origin of the view unspecified.

## Compare a distant outline

Choose two outer features on nearly the same distant plane and reserve a third. For a level view with little perspective change, estimate the middle feature’s horizontal fraction as (middle − left) / (right − left).

If the features lie at 100, 260 and 500 pixels, the fraction is 0.40. A second view whose endpoints are 50 and 350 should place the middle feature near 170. Check the contour above and below that point. Allow for uncertain edges. A large change of viewpoint, lens distortion or curved panorama can invalidate this approximation.

## Choose the precision

| Evidence | Location to give |
|---|---|
| A unique fixed layout agrees with an independent view and excludes a credible rival | Named public site, city and country |
| A recognizable distant landmark is visible | Name of the visible landmark and its locality |
| Several branches or lookalike landmarks in one city remain plausible | City and country |
| A language or landscape is compatible with several regions | A supported broader region, or unresolved if no region is defensible |
| The strongest clues conflict or remain unreadable | Location unresolved |

## Verify the map point

1. Look up the identified public place in a reliable map, official site plan or geographic register. Match the feature name, locality, branch and visible surroundings. Prefer coordinates explicitly attached to the feature. The center of a map viewport can be elsewhere.
2. Check the point against the matched layout. For a large public site, use the verified feature pin and label it. Use an entrance or public viewpoint only if that specific feature is established. If several pins disagree, resolve the feature or use the named-place fallback.
3. Use WGS84 decimal degrees. Check that latitude is between −90 and 90 and longitude between −180 and 180. Write negative south and west coordinates with the ASCII minus sign. Use decimal points and preserve source precision. Check the hemisphere and locality even if both numbers fall within range.
4. Put the same latitude and longitude into the Google Maps search query, separated by `%2C` with no space. Check that decoding the query gives the displayed pair in the same order. For a name-only link, include the locality and country when known and encode the complete query once. Return a separate link for each location.
