import { Link, useLoaderData } from "react-router";
import { useMemo } from "react";
import {
  useReactTable,
  getCoreRowModel,
  flexRender,
  createColumnHelper,
  type ColumnDef,
} from "@tanstack/react-table";
import type { Route } from "./+types/index";

type Professional = {
  full_name: string;
  email: string;
  phone: string;
  job_title: string;
  company_name: string;
  source: string;
};

export function meta({}: Route.MetaArgs) {
  return [
    { title: "Professionals" },
    { name: "description", content: "View all professionals" },
  ];
}

export async function loader({}: Route.LoaderArgs) {
  try {
    const response = await fetch("http://localhost:8000/api/professionals");
    
    if (!response.ok) {
      console.error("Failed to fetch professionals");
      return { professionals: [] };
    }
    
    const data = await response.json();
    return { professionals: data };
  } catch (error) {
    console.error("Error fetching professionals:", error);
    return { professionals: [] };
  }
}

export default function Professional() {
  const { professionals } = useLoaderData<typeof loader>();

  const columnHelper = createColumnHelper<Professional>();

  const columns = useMemo<ColumnDef<Professional, any>[]>(
    () => [
      columnHelper.accessor("full_name", {
        header: "Name",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("email", {
        header: "Email",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("phone", {
        header: "Phone",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("job_title", {
        header: "Job Title",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("company_name", {
        header: "Company",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("source", {
        header: "Source",
        cell: (info) => (
          <span className="capitalize">{info.getValue()}</span>
        ),
      }),
    ],
    [columnHelper]
  );

  const table = useReactTable({
    data: professionals,
    columns,
    getCoreRowModel: getCoreRowModel(),
  });

  return (
    <div className="bg-gray-950 min-h-[calc(100vh-4rem)] py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        <div className="bg-gray-900 rounded-lg shadow-xl border border-gray-800 p-8">
          <div className="flex justify-between items-center mb-6">
            <h1 className="text-2xl font-bold text-gray-100">
              Professionals
            </h1>
            <Link
              to="/professionals/add"
              className="bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-gray-900 transition-colors duration-200"
            >
              Add
            </Link>
          </div>

          {professionals.length === 0 ? (
            <div className="text-center py-12">
              <p className="text-gray-400 text-lg mb-4">No professionals found</p>
              <p className="text-gray-500 text-sm">Add your first professional to get started</p>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  {table.getHeaderGroups().map((headerGroup) => (
                    <tr key={headerGroup.id} className="border-b border-gray-700">
                      {headerGroup.headers.map((header) => (
                        <th
                          key={header.id}
                          className="px-4 py-3 text-left text-sm font-semibold text-gray-300"
                        >
                          {header.isPlaceholder
                            ? null
                            : flexRender(
                                header.column.columnDef.header,
                                header.getContext()
                              )}
                        </th>
                      ))}
                    </tr>
                  ))}
                </thead>
                <tbody>
                  {table.getRowModel().rows.map((row) => (
                    <tr
                      key={row.id}
                      className="border-b border-gray-800 hover:bg-gray-800/50 transition-colors"
                    >
                      {row.getVisibleCells().map((cell) => (
                        <td
                          key={cell.id}
                          className="px-4 py-3 text-sm text-gray-300"
                        >
                          {flexRender(
                            cell.column.columnDef.cell,
                            cell.getContext()
                          )}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

