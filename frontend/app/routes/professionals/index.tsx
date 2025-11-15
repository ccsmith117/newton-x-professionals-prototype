import { Link } from "react-router";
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

export default function Professional() {
  // Mock data matching the Professional model
  const mockData: Professional[] = useMemo(
    () => [
      {
        full_name: "John Doe",
        email: "john.doe@example.com",
        phone: "(555) 123-4567",
        job_title: "Senior Software Engineer",
        company_name: "Tech Corp",
        source: "direct",
      },
      {
        full_name: "Jane Smith",
        email: "jane.smith@consulting.com",
        phone: "(555) 234-5678",
        job_title: "Product Manager",
        company_name: "Innovation Labs",
        source: "partner",
      },
      {
        full_name: "Robert Johnson",
        email: "robert.j@startup.io",
        phone: "(555) 345-6789",
        job_title: "CTO",
        company_name: "StartupCo",
        source: "internal",
      },
    ],
    []
  );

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
    data: mockData,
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
        </div>
      </div>
    </div>
  );
}

