import React from 'react'
import { Admin, Resource, ListGuesser } from 'react-admin'
import simpleRestProvider from 'ra-data-simple-rest'

const dataProvider = simpleRestProvider('http://localhost:8000/api')

export default function App() {
  return (
    <Admin dataProvider={dataProvider}>
      <Resource name="tasks" list={ListGuesser} />
      <Resource name="projects" list={ListGuesser} />
      <Resource name="teams" list={ListGuesser} />
    </Admin>
  )
}
