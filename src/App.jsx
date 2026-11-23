import React, {useState, useEffect} from 'react';

function App(){
  const[name, setname] = useState([]);
  const[problem, setproblem] = useState('');
  const[priority, setpriority] = useState('');
  const[status, setstatus] = useState('');
  useEffect(() => {
    async function loadItems() {
      try {
        const response = await fetch(`${API_URL}/items`)
        if (!response.ok) {
          throw new Error('Could not load items from the server.')
        }
        setItems(await response.json())
      } catch (error) {
        setError(error.message)
      } finally {
        setLoading(false)
      }
    }
loadItems()
  }, [])}
