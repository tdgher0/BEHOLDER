export const guided = new URLSearchParams(location.search).get('collection') !== 'all';

export const itinerary = [
  'ae4f0aee1a7520e600ba4680', // Heart of the Andes
  '0c8fa73933ff3636dfc5787b', // Krishna
  'b905f80e1e8e14dd797a20b2', // Socrates
  '43e361b377acd73ac499df8c', // Starry Night
  '11d7f58a577b36f4ed377d56', // Horse Fair
  '338a7802da0dc935b9e0cf7f', // Pareja
  'cd3f0c09881e80371db8444c', // Ambassadors
  'e40b6b16778f6f8017b2d585', // Willows and Bridge
  '4bcf0e73db863863cbb59198', // Great Wave
  '3b89ef79f29e9facfdd50875', // Gulf Stream
  '4fd165b366f68a6406bb5a86', // Temeraire
  '6153bc3e91ebd3a7a0567466', // Wheat Field
];

export const notes: Record<string, {detail: string; source?: string}> = {
  '43e361b377acd73ac499df8c': {
    detail: 'The village was invisible from his window. Van Gogh drew on other views to build it and brought the cypress closer. That quiet town under the restless sky exists only here.',
    source: 'https://www.moma.org/collection/works/79802',
  },
  'cd3f0c09881e80371db8444c': {
    detail: 'Imagine walking away to the right. As the two men and their treasures become harder to see, the skull comes into focus. Holbein made the viewer’s departure part of a reminder that life ends.',
  },
  '4bcf0e73db863863cbb59198': {
    detail: 'The wave gets the applause, but Mount Fuji gave the series its name. Hokusai used indigo and imported Prussian blue. See how the snowy peak echoes the white tips of the sea.',
    source: 'https://www.metmuseum.org/art/collection/search/45434',
  },
  '4fd165b366f68a6406bb5a86': {
    detail: 'At the Royal Academy in 1839, Turner paired this scene with lines about a ship that no longer flies the flag she once carried into battle. Look for the smoke rising where a flag might catch the wind.',
  },
};
