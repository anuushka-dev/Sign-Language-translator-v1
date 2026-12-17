import { fireEvent, render, screen } from '@testing-library/react';

jest.mock('socket.io-client', () => jest.fn());
jest.mock('axios', () => ({}));
jest.mock('react-webcam', () => () => { throw new Error('Unexpected webcam'); });

test('practice mode builds text without a camera or a server', () => {
  process.env.REACT_APP_PREVIEW = 'true';
  const App = require('./App').default;
  render(<App />);
  expect(require('socket.io-client')).not.toHaveBeenCalled();
  const click = name => fireEvent.click(screen.getByRole('button', { name }));
  click('H');
  click('I');
  expect(screen.getByText('HI')).toBeInTheDocument();
  click('Delete');
  expect(screen.getByText('H', { selector: 'div' })).toBeInTheDocument();
  click('Clear');
  expect(screen.getByText(/Your sentence/)).toBeInTheDocument();
});
